"""Search formula witnesses and solve intervened equations in topological order."""
import itertools
import json
import sys
from dataclasses import dataclass
from functools import lru_cache


def subsets(items):
    seq = tuple(items)
    for k in range(len(seq) + 1):
        yield from itertools.combinations(seq, k)


@dataclass(frozen=True)
class Formula:
    mentions: frozenset
    true_at: frozenset


def solve_case(model, case):
    nodes = model["nodes"]
    names = tuple(n["name"] for n in nodes)
    domains = dict(model["exogenous"])
    domains.update({n["name"]: n["values"] for n in nodes})

    def vectors(keys):
        for vals in itertools.product(*(domains[k] for k in keys)):
            yield dict(zip(keys, vals))

    worlds = list(vectors(names))
    universe = frozenset(range(len(worlds)))

    def solution(fixed):
        state = model["context"].copy()
        for node in nodes:
            key = node["name"]
            if key in fixed:
                state[key] = fixed[key]
            else:
                index = 0
                for p in node["parents"]:
                    index = index * len(domains[p]) + domains[p].index(state[p])
                state[key] = node["table"][index]
        return {k: state[k] for k in names}

    actual = solution({})

    def formula(ast):
        op, *args = ast
        if op in ("=", "!="):
            key, val = args
            return Formula(frozenset([key]), frozenset(
                i for i, w in enumerate(worlds) if (w[key] == val) == (op == "=")))
        assert op in ("and", "or")
        parts = [formula(a) for a in args]
        occurrences = frozenset().union(*(p.mentions for p in parts))
        truth = universe if op == "and" else frozenset()
        for p in parts:
            truth = truth & p.true_at if op == "and" else truth | p.true_at
        return Formula(occurrences, truth)

    def assigned(d):
        return formula(["and", *(["=", k, v] for k, v in d.items())])

    def combine(f, g):
        return Formula(f.mentions | g.mentions, f.true_at & g.true_at)

    cause = assigned(case["cause"])
    target = formula(case["target"])
    ai = worlds.index(actual)
    ac1 = ai in cause.true_at & target.true_at

    @lru_cache(None)
    def hp2(keys):
        for frozen in subsets(k for k in names if k not in keys):
            fixed = {k: actual[k] for k in frozen}
            for alt in vectors(keys):
                if worlds.index(solution(fixed | alt)) not in target.true_at:
                    return True
        return False

    keys = tuple(case["cause"])
    hp = (ac1, hp2(keys), not any(hp2(s) for s in subsets(keys) if s != keys))
    cf = model.get("lewis") if case.get("column") == "C2" else None
    if cf:
        ri = {tuple(x) for x in cf["R"]}
        projections = [worlds.index({k: s[k] for k in names}) for s in cf["states"]]
        ai = projections[cf["s"]]

    def counterfactual(f, witness):
        if ai not in witness.true_at:
            return False
        admissible = witness.true_at - f.true_at
        if cf:
            states = [i for i, w in enumerate(projections) if w in admissible]
            def closer(i, j):
                s = cf["s"]
                return (s, i, j) in ri and (s, j, i) not in ri
            return all(projections[j] not in target.true_at for j in states
                       if not any(closer(i, j) for i in states))
        variables = f.mentions | witness.mentions
        for i in admissible:
            partial = {k: worlds[i][k] for k in variables}
            if worlds.index(solution(partial)) not in target.true_at:
                return True
        return False

    lang = case["language"]
    probe = case.get("probe")
    if probe and lang in ("W4", "W5"):
        w, weaker = formula(probe["witness"]), formula(probe["weaker"])
        # W4 probes in the supplied input are single positive clauses.
        def clause(ast):
            return ast[0] == "=" or (ast[0] == "or" and all(t[0] == "=" for t in ast[1:]))
        assert lang == "W5" or all(clause(a) for a in probe.values())
        if (cause.true_at < weaker.true_at and counterfactual(cause, w)
                and counterfactual(weaker, w)):
            return hp, (ai in cause.true_at & target.true_at, True, False)

    if lang == "W5":
        # A valid assignment formula has no strictly weaker consequence.
        if cf and cause.true_at == universe:
            assert counterfactual(cause, cause)
            return hp, (ai in target.true_at, True, True)
        raise ValueError("W5 instance outside the proved certificate cases")

    def language():
        if lang == "W4":
            # Every Boolean truth table on a support has a positive CNF here.
            # Only actual-true formulas can be witnesses or relevant weakenings.
            for support in subsets(names):
                subrows = list(vectors(support))
                base = {k: worlds[ai][k] for k in support}
                for extra in subsets(v for v in subrows if v != base):
                    keep = [base, *extra]
                    yield Formula(frozenset(support), frozenset(
                        i for i, w in enumerate(worlds)
                        if {k: w[k] for k in support} in keep))
            return
        literals = [["=", k, worlds[ai][k]] for k in names]
        if lang == "W2":
            literals.extend(["!=", k, val] for k in names for val in domains[k]
                            if val != worlds[ai][k])
        assert lang in ("W1", "W2", "W3", "W1+clause")
        for lits in subsets(literals):
            conjunction = formula(["and", *lits])
            if lang != "W3":
                yield conjunction
            else:
                for alt in vectors(keys):
                    if alt != case["cause"]:
                        guard = Formula(cause.mentions, cause.true_at | assigned(alt).true_at)
                        yield combine(guard, conjunction)
        if lang == "W1+clause":
            yield formula(case["extra"])

    family = set(language())
    actually_true = [g for g in family if ai in g.true_at]

    def raw(f):
        return any(counterfactual(f, w) for w in actually_true)

    prime = (ai in cause.true_at & target.true_at, raw(cause),
             not any(cause.true_at < g.true_at and raw(g) for g in actually_true))
    return hp, prime


if __name__ == "__main__":
    with open(sys.argv[1]) as f:
        data = json.load(f)
    out = {}
    for c in data["cases"]:
        out[c["id"]] = solve_case(data["models"][c["model"]], c)
    print(json.dumps(out, sort_keys=True))
