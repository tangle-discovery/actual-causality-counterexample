"""Determine realizability from violated equations in complete valuations."""
from itertools import combinations, product
import json
import sys


def run(model, item):
    variables = tuple(n['name'] for n in model['nodes'])
    ranges = {n['name']: tuple(n['values']) for n in model['nodes']}
    space = set(product(*(ranges[k] for k in variables)))
    idx = {k: i for i, k in enumerate(variables)}
    all_ranges = model['exogenous'] | ranges
    rules = []
    for node in model['nodes']:
        keys = node['parents']
        args = product(*(all_ranges[k] for k in keys))
        rules.append(dict(zip(args, node['table'], strict=True)))

    def violations(row):
        valuation = dict(zip(variables, row)) | model['context']
        return {i for i, n in enumerate(model['nodes'])
                if row[i] != rules[i][tuple(valuation[k] for k in n['parents'])]}

    defects = {w: violations(w) for w in space}
    actual, = [w for w in space if not defects[w]]

    def evaluate(ast, w):
        op = ast[0]
        if op == '=':
            return w[idx[ast[1]]] == ast[2]
        if op == '!=':
            return w[idx[ast[1]]] != ast[2]
        assert op in ('and', 'or')
        quantifier = all if op == 'and' else any
        return quantifier(evaluate(term, w) for term in ast[1:])

    target = {w for w in space if evaluate(item['target'], w)}
    lost = space - target
    indices = frozenset(idx[k] for k in item['cause'])
    cause_set = {w for w in space if all(w[idx[k]] == v for k, v in item['cause'].items())}
    ac1 = actual in cause_set and actual in target

    def dependent(changed):
        return any(all(w[i] == actual[i] for i in defects[w] - changed) for w in lost)

    proper = (frozenset(js) for length in range(len(indices))
              for js in combinations(indices, length))
    hp = [ac1, dependent(indices), not any(dependent(js) for js in proper)]

    lewis = model.get('lewis') if item.get('column') == 'C2' else None
    if lewis:
        labels = [tuple(s[k] for k in variables) for s in lewis['states']]
        origin = lewis['s']
        pre = {(i, j) for s, i, j in lewis['R'] if s == origin}
        predecessors = [{i for i, k in pre if k == j and (j, i) not in pre}
                        for j in range(len(labels))]
        actual = labels[origin]
    ac1p = actual in cause_set and actual in target
    lang = item['language']

    if lang in ('W4', 'W5') and not lewis:
        # A positive CNF true at every assignment can mention every variable.
        # The clause excluding only one losing valuation is a maximal weakening.
        outside = space - cause_set
        raw = bool(outside & lost)
        if lang == 'W5' and not (raw and len(outside) >= 2):
            raise ValueError('Additional modal minimality reasoning required')
        return hp, [ac1p, raw, not (raw and len(outside) >= 2)]

    if lang in ('W4', 'W5') and lewis and cause_set == space:
        # tau = the candidate. Its conjunction with its negation has no states.
        assert not any(w not in cause_set and w in cause_set for w in labels)
        return hp, [ac1p, True, True]

    def rectangles():
        local = []
        for i, name in enumerate(variables):
            domain = ranges[name]
            options = [None]
            if lang == 'W2':
                other = [x for x in domain if x != actual[i]]
                for n in range(len(other) + 1):
                    for permitted in combinations(other, n):
                        entry = frozenset((*permitted, actual[i]))
                        if len(entry) < len(domain) or len(domain) == 1:
                            options.append(entry)
            else:
                options.append(frozenset([actual[i]]))
            local.append(options)
        for box in product(*local):
            support = frozenset(i for i, side in enumerate(box) if side is not None)
            region = {w for w in space if all(w[i] in box[i] for i in support)}
            yield support, region

    candidates = []
    assert lang in ('W1', 'W2', 'W3', 'W1+clause')
    for support, region in rectangles():
        if lang != 'W3':
            candidates.append((support, region))
        else:
            sorted_keys = sorted(indices)
            extras = {tuple(w[i] for i in sorted_keys) for w in space - cause_set}
            for extra in extras:
                second = {w for w in space if tuple(w[i] for i in sorted_keys) == extra}
                candidates.append((support | indices, region & (cause_set | second)))
    if lang == 'W1+clause':
        clause = item['extra']
        assert clause[0] == 'or' and all(t[0] == '=' for t in clause[1:])
        support = frozenset(idx[t[1]] for t in clause[1:])
        candidates.append((support, {w for w in space if evaluate(clause, w)}))

    def raw(form_vars, form_region):
        for cond_vars, cond_region in candidates:
            if actual not in cond_region:
                continue
            entrants = cond_region - form_region
            if lewis:
                live = {j for j, label in enumerate(labels) if label in entrants}
                if all(labels[j] in lost for j in live if not (live & predecessors[j])):
                    return True
            elif any(defects[w] <= form_vars | cond_vars for w in entrants & lost):
                return True
        return False

    blockers = ((sup, region) for sup, region in candidates if cause_set < region)
    return hp, [ac1p, raw(indices, cause_set), not any(raw(*g) for g in blockers)]


if __name__ == '__main__':
    package = json.load(open(sys.argv[1]))
    print(json.dumps({q['id']: run(package['models'][q['model']], q)
                      for q in package['cases']}, sort_keys=True))
