---
kind: result
evidence_artifacts: [artifacts/cases.json, artifacts/direct.py, artifacts/expected.json, artifacts/relational.py]
review_pdf_sources: [{"url": "https://arxiv.org/pdf/2511.21260v1.pdf", "page": 8, "sha256": "1143b447fecd46512839e9419c9289be8978e7489646cf728ae2a7eb1afb2383"}, {"url": "https://arxiv.org/pdf/2511.21260v1.pdf", "page": 6, "sha256": "1143b447fecd46512839e9419c9289be8978e7489646cf728ae2a7eb1afb2383"}, {"url": "https://arxiv.org/pdf/2511.21260v1.pdf", "page": 7, "sha256": "1143b447fecd46512839e9419c9289be8978e7489646cf728ae2a7eb1afb2383"}, {"url": "https://arxiv.org/pdf/2511.21260v1.pdf", "page": 9, "sha256": "1143b447fecd46512839e9419c9289be8978e7489646cf728ae2a7eb1afb2383"}, {"url": "https://arxiv.org/pdf/2511.21260v1.pdf", "page": 4, "sha256": "1143b447fecd46512839e9419c9289be8978e7489646cf728ae2a7eb1afb2383"}, {"url": "https://arxiv.org/pdf/2511.21260v1.pdf", "page": 14, "sha256": "1143b447fecd46512839e9419c9289be8978e7489646cf728ae2a7eb1afb2383"}]
---

# The signed-literal counterexample

| Row | C1 | C2 under the printed quantifiers |
|---|---|---|
| W1 | Forward only, with a singleton exception to the published converse | Trivial |
| W2 | **Diverge**, even with all endogenous ranges of size at least two | Trivial |
| W3 | Diverge | Agree |
| W4 | Diverge | Trivial |
| W5 | Triviality and the forward implication fail. Whole-language converse unclassified. | Trivial |

**The decisive cell is W2,C1.** The model and its two hand calculations are in [W2 C1](#w2-c1). They alone imply the REFUTED verdict. Source attribution for all ten entries is in the [table](table.md). The finite countermodel checks, including three source controls with their precise scopes, are at the [end](#independent-computation).

## Definitions and scope

Write χ for the candidate assignment and ψ for the effect. In the modified HP definition, a contingency fixes variables outside the candidate to their actual values. AC3 tests every proper subtuple. In the abstract definition let E_C(α) mean that there is an actually true τ in C for which (¬α ∧ τ) → ¬ψ holds. AC3′ rejects χ if any γ in C satisfies E_C(γ) and is strictly weaker than χ. Strict weakness means that every legal valuation satisfying χ satisfies γ, and some legal valuation satisfies γ without satisfying χ, for the Boolean comparisons used below. Every endogenous valuation can occur in a constant-equation recursive model. Validity is over the fixed signature, including its ranges. The formal direction of implication in Definition 4.1 governs, even though the introductory sketch reverses it. [Definitions 2.1 and 4.1](https://arxiv.org/html/2511.21260v1)

In C1 an arrow with Boolean antecedent β succeeds if some valuation of **all and only** the endogenous variables occurring in β satisfies it and intervening with precisely those values produces the consequent. An impossible Boolean antecedent therefore fails. In C2 the arrow quantifies universally over the minimal antecedent states, so an impossible antecedent succeeds. We use propositional effects, as in the HP comparison. Every witness and every exhibited blocker is propositional, even for the negative W5 result. None requires a decision procedure for logical validity of arbitrary modal formulas. [Sections 2.2, 3.1 and 3.2](https://arxiv.org/html/2511.21260v1)

The v1 HTML uses Theorems 1 and 2 and Proposition 4.2. The v1 PDF itself uses 4.2, 4.5 and 4.3, respectively, as in the proceedings. Section 2.1 permits every nonempty finite endogenous range. This matters for three supplementary converse counterexamples. The main one uses a ternary root and two binary variables. [Printed paper, pp. 163, 167–168](https://arxiv.org/pdf/2511.21260v1.pdf#page=8)

## W1 C1

**Forward always. Agreement if all candidate coordinates have at least two possible values.** The core of Halpern–Pass Theorem 1 is an equivalence before minimality. An HP witness (x′,W,w*) gives τ=(W=w*). Since ψ actually holds, an intervention entirely at actual values preserves the actual solution, so x′ differs from x. The §3.1 antecedent mentions exactly X∪W. Conversely, any true W1 witness specifies the actual value of every variable it mentions. In a satisfying intervention for ¬χ∧τ the X part changes the tuple, and every additional variable is frozen at its actual value. Overlap with X fixes some of its components. Taking W to consist of the mentioned variables outside X yields AC2. This applies to each consistent conjunction, including the empty one. [Halpern–Pass, Appendix A](https://arxiv.org/html/2511.21260v1#A1)

A positive conjunction entailed by χ consists of some of its equalities and, possibly, equalities on singleton coordinates. In particular any *strictly* weaker such conjunction omits a nonconstant coordinate of χ. Intervening on singleton coordinates never changes an equation as a function. If the weaker conjunction passes E, the just-proved equivalence gives an AC2 witness for a proper subtuple of χ after these redundant coordinates are removed. This proves the forward implication. Conversely, when every candidate coordinate has at least two values, each proper subtuple is strictly weaker. Thus an AC3 failure gives an AC3′ failure. This supplies the minimality step in the usual Theorem 1 control.

**The singleton boundary.** Use one exogenous U of range {0}, u=0, and two endogenous constants A:=0 with range {0,1} and D:=0 with range {0}. Take χ=(A=0∧D=0), ψ=(A=0). AC1 holds. Setting A←1,D←0 satisfies AC2 with W empty. A alone achieves the same loss, so HP fails AC3. In C1, χ holds at one of the two legal endogenous valuations. Its only strictly weaker Boolean consequences are valid at both. Their negations admit no consistent assignment, so none passes E. For W1 and W2 take the true witness D=0 and change (A,D) to (1,0). For W3 take D=0 conjoined with the guard (A,D)=(0,0) ∨ (A,D)=(1,0). For W4 the W1 witness suffices. In all four cases AC1′–AC3′ hold. The same model supplies the padding counterexample wherever cited below. This qualification to the paper's W1 statement is unnecessary for the main refutation.

## W2 C1

**Both implications fail in the following one model.** Take exogenous U with range {0} and context U=0. The endogenous variables, in topological order, are A∈{0,1,2}, B∈{0,1}, Y∈{0,1}. The full equations are A:=0, B:=0 and Y:=1 if A∈{0,2}, Y:=0 if A=1. The only edge is A→Y. The actual tuple is (0,0,1). In both queries ψ is Y=1. These are independent root variables with a separate, changing outcome.

| do(A←a), with B free or fixed | a=0 | a=1 | a=2 |
|---|---:|---:|---:|
| Y from its equation | 1 | 0 | 1 |
| Y when frozen at its actual value | 1 | 1 | 1 |

**HP yes, abstract no for χ=(A=0).** AC1 holds. AC2 uses W empty and A←1. For the empty candidate, freezing any subset at actual values reproduces the actual solution, so AC3 holds. AC1′ holds. Set τ=(A≠2), a true W2 conjunct. The variables of ¬χ∧τ are exactly {A}. The assignment A=1 is admissible and produces Y=0, so AC2′ holds. Now take γ=(A≠1). It belongs to W2. It follows from A=0 and admits A=2, so the implication is strict. For γ use the same τ. The antecedent is (A=1)∧(A≠2) and the same intervention produces Y=0. Thus E_W2(γ) holds and AC3′ fails. The clause triples are **111 / 110**. With W1, the empty conjunction witnesses loss for A=0 and its only strictly weaker W1 consequence is true everywhere, so the W1 cause judgment is yes. One can equally use B=0 as the W1 witness.

**HP no, abstract yes for χ=(B=0).** AC1 holds. Under either intervention on B and any actual-value freeze from {A,Y}, A stays 0, and Y is 1 whether computed or frozen. This exhausts AC2 and shows it fails. The empty candidate again fails AC2, so AC3 by itself holds. AC1′ holds. Use τ=(A≠2). Now the occurrence set of ¬χ∧τ is **{B,A}**. Choose B=1,A=1. This satisfies the antecedent, and the equations give Y=0. For AC3′, any conjunction of literals entailed by B=0 has each conjunct individually entailed by B=0. No literal on A or Y is entailed, since both are unconstrained in testing the logical implication. The only nontrivial entailed B-literals are B=0 and B≠1, each equivalent to χ. Consequently any strict W2 weakening is tautological and cannot pass E in C1. The triples are **101 / 111**. With W1, every additional mentioned variable would be pinned at its actual value, so B fails AC2′.

The first query exploits a strict weakening of the *candidate*. The second exploits a true but non-singleton restriction on a *contingency* variable. If every endogenous range is binary, each negative literal has an equivalent positive equality on the very same variable. Replacing literals preserves actual truth, implication, and all occurrence sets. It therefore preserves E and AC3′, recovering Theorem 1 for W2 in that subfamily. The full signed-conjunct assertion in §4.1 has no binary hypothesis. [Statement after Theorem 1, printed p. 167](https://arxiv.org/pdf/2511.21260v1.pdf#page=8)

## W3 C1

**Diverge.** In the ternary model with χ=(A=0), let τ=(A=0∨A=1) and γ=(A=0∨A=2). Both are legal guarded formulas, using an empty positive part. The actual assignment satisfies τ. For both ¬χ∧τ and ¬γ∧τ choose A=1. In each case the occurrence set is {A}, and Y=0 results. The valuation A=2 proves χ strictly implies γ. Thus AC3′ fails for the HP cause. The converse fails by the two-valuation padding model in [W1 C1](#w1-c1).

More generally, guarded E on χ itself is equivalent to AC2. Any satisfying alternative is the second member of the guard, and extra positive equalities pin actual values outside X. Conversely insert the HP alternative into the guard. If the tuple X has at least three possible joint values and an HP alternative z works, pick t different from x and z. Then γ=(X=x∨X=t) is strictly weaker and the original witness with guard (X=x∨X=z) works for γ. All X variables still occur. Thus no such assignment cause passes AC2′ and AC3′ together in W3,C1. This explains the ternary failure without referring to Lewis vacuity.

## W4 C1

**Diverge.** The positive clauses τ and γ in [W3 C1](#w3-c1) give the same forward countermodel in W4. The padding model gives the reverse countermodel. There is a sharper description on finite signatures. Let Ω be the product of the endogenous ranges. Assuming AC1′ and propositional χ,ψ, the abstract W4 verdict is yes exactly when Ω outside χ consists of a single valuation v and ψ is false at v.

Indeed E_W4(α) is equivalent to the existence of a valuation falsifying both α and ψ. For necessity use the post-intervention valuation, which agrees with the chosen assignment on all antecedent variables. For sufficiency take the conjunction, over all endogenous K, of the positive clause listing K=k for every k∈R(K). This witness is true and mentions all variables, so the prescribed intervention can set the entire valuation. For a losing v outside χ, the clause consisting of all equalities K=k with k≠v(K) is false precisely at v. If there is any other valuation outside χ, this clause is a strictly weaker W4 formula passing E. If v is the only one, every strict Boolean weakening is valid, and its negation has no admissible assignment. This proves the criterion. In particular, on signatures with all ranges of size at least two, a nonempty assignment cause meeting the criterion has just one binary variable in the entire endogenous signature. It then passes HP by changing that variable.

**Rock control.** In Example 2.2 U ranges over 00,01,10,11 and U=11. All five endogenous variables are binary. ST and BT are the first and second bits of U, SH:=ST, BH:=BT∧¬SH, BS:=SH∨BH. The actual state has ST=BT=SH=BS=1, BH=0. The target is BS=1. For ST=1, changing ST to 0 with BH frozen at 0 gives BS=0. Its empty subcandidate cannot change the outcome. This gives HP and W1 both yes. For BT=1, ST and SH stay 1 under every legal actual-value freeze and every change of BT. Hence HP and W1 both give no. These are the two Theorem 1 fixture controls. [Example 2.2](https://arxiv.org/html/2511.21260v1)

Add just τ₀=(SH=0∨BH=0) to W1. It holds via BH=0. For BT=1 use BT←0, SH←0, BH←0. Those are exactly the three variables of the antecedent and BS becomes 0. Among W1 formulas only tautological strict weakenings of BT=1 exist. The newly admitted τ₀ is not entailed by BT=1, as the valuation BT=SH=BH=1 shows. AC3′ therefore holds in this extension. This reproduces the paper's rock verdict **101 / 111**. In full W4 the additional γ=(BT=1∨SH=1) is strictly weaker. For ¬γ∧τ₀ exactly the same three-variable intervention works. AC3′ fails, giving **101 / 110**. The printed calculation supplies the AC2′ witness in both languages. An abstract **yes** for the *full* W4 rock cell is incompatible with Definition 4.1. [Section 4.1, printed p. 167](https://arxiv.org/pdf/2511.21260v1.pdf#page=8)

## W5 C1

**Triviality fails, and so does HP ⇒ abstract.** Use the ternary A=0 query. The positive disjunctions τ=(A=0∨A=1) and γ=(A=0∨A=2) are in W5. The W3 hand calculation proves AC1′ and AC2′ and supplies a strictly weaker formula passing AC2′. The latter is an existential certificate of failure of AC3′ over the *whole* language. Adding more witnesses or more weakenings cannot erase this particular certificate. HP gives yes and abstract gives no, with the nonconstant outcome Y=1. This conclusion only uses arrows with Boolean antecedents, so does not rely on how to evaluate an antecedent containing another modal formula. The general converse for W5,C1 is outside the refutation proved here.

## Which C2 models exist?

The wording of §4.2 quantifies equation agreement over **every base state s**. Combine this with strict centering from §3.2. At s, take any endogenous K and assign every variable other than K its own value at s. The closest state satisfying this partial assignment is s itself. Equation agreement forces K(s)=F_K(s restricted to the other variables). Thus every state satisfies **every original equation**. Condition (b) also realizes every assignment to the variables. If some range R(K) contains two different values, fix the other variables and realize the two valuations differing only in K. The same function value F_K would have to equal both. This contradiction shows that **all endogenous ranges must be singletons**. It uses neither acyclicity nor (c). It already prevents the proposed bomb model of any positive combination length. [Sections 3.2 and 4.2, printed pp. 166–167](https://arxiv.org/pdf/2511.21260v1.pdf#page=8)

This point concerns the 2025 formulation of correspondence. In Halpern's earlier construction the ordering that represents T's interventions is prescribed at the distinguished worlds w_u determined by the equations. The construction explicitly discusses other worlds and the freedom in their orderings. Theorem 3.4 compares (T,u) with (M_T,w_u). Substituting that different quantifier into the 2025 grid would change the class being tested. [Halpern, Theorem 3.4 and construction on p. 12 of the preprint](https://arxiv.org/pdf/1106.2647#page=12)

For a full C2 fixture take U∈{0}, u=0, one endogenous D∈{0} and D:=0. Set S={s}, π(s)=(U=0,D=0), R={(s,s,s)}. Reflexivity, transitivity and centering hold. For (a) the sole other-variable assignment is U=0 and its closest state has D=0. For (b) the sole assignment is realized. For (c) every proposition consistent with U=0 holds at s and its closest states keep U=0. The designated state has context 0. Use χ=(D=0), ψ=(D=0). This fully specifies a legal recursive pair. More generally, where a C2 pair exists, every intervention on endogenous variables preserves their unique values, so HP AC2 always fails for an actual propositional effect. Every assignment candidate is signature-valid. Consequently it has no strictly weaker consequence, even in the modal language. These two facts give the following five entries.

## W1 C2

**Trivial.** For every actual assignment cause candidate, the positive conjunction χ itself is an actual W1 witness. No state satisfies ¬χ∧χ. The Lewis arrow holds and AC3′ has no blocker. The one-state model above gives **101 / 111**, so the converse implication fails, while the forward implication is vacuous. A nondegenerate bomb illustration would require different model-class hypotheses.

## W2 C2

**Trivial.** The same positive witness lies in W2. All candidates are signature-valid, so enlarging the minimality pool cannot produce a strict weakening. The same C2 pair and witness give **101 / 111**.

## W3 C2

**Agree.** Theorem 2 of Halpern–Pass says the two judgments coincide. On the literal C2 class every joint range R(X) has just one value, even for the empty tuple. There is no x*≠x. The required guard cannot be formed, so W3 is empty. AC2′ and HP AC2 both fail. In the one-state control the exact triples are **101 / 101**. This is a proof in both directions under the stated quantifiers. The Appendix's proposed HP-to-guard construction has no nontrivial positive instance under those quantifiers. [Theorem 2 and its appendix proof](https://arxiv.org/html/2511.21260v1#A1)

## W4 C2

**Trivial.** Each equality of the positive witness χ can be written as a one-literal clause. The proof of W1,C2 applies, with **101 / 111** in the same fixture.

## W5 C2

**Trivial on the literal C2 class.** The W1 witness remains available. Signature-validity of χ excludes every strictly weaker formula. Again the hand verdict in the same fixture is **101 / 111**. The general effect of unrestricted witnesses in Lewis semantics is quite different on a signature admitting nonvalid candidates, as the next section explains.

## L1 and L2

**L1 is false.** Forward in Theorem 1 means *modified HP cause implies abstract cause*. E_C(α) is monotone in C, since the old witness remains available. For an old cause χ, survival under an inclusion C⊆C′ is equivalent to these two requirements together: every old strictly weaker formula continues to fail E under C′, and every newly admitted strictly weaker formula fails E under C′. This follows by partitioning the quantifier in AC3′, while AC1′ and E(χ) persist. W1⊂W2 satisfies neither a general preservation theorem nor the claimed forward implication. Our A=0 query changes from an abstract cause to a noncause because A≠1 becomes eligible. It remains an HP cause.

**L2 fails for actual causation in C1.** There is an exact propositional observation behind the suggested disjunction argument. For actual Boolean χ,ψ suppose C admits τ=(χ∨¬ψ). Then E_C(χ) holds iff ¬χ∧¬ψ has a legal valuation, for Boolean witnesses under §3.1. The displayed τ is true. A joint falsifier lets us intervene on all variables of χ and ψ occurring in the antecedent and makes ψ false. Conversely, the post-intervention valuation of any successful Boolean witness must falsify both. The availability of this disjunction is sufficient to obtain that equivalence and is not necessary for individual instances. It addresses AC2′ only. The W5,C1 model above independently witnesses failure of AC3′. No Boolean witness set can give the proposed universal triviality in C1 even for every actual effect: a tautological effect can never be falsified by an intervention. The ternary example establishes failure with a contingent effect.

**Exact Lewis condition at the top.** If C contains a valid formula T, then for actual χ and ψ the full abstract verdict is yes **if and only if χ is valid** (in the same domain of validity used by AC3′). Indeed E_C(T) holds via τ=T and the impossible antecedent. If χ is nonvalid, T is a strictly weaker formula and blocks it. If χ is valid, τ=T also witnesses E_C(χ), and no strictly weaker formula exists. In particular for W5 with all assignment candidates, triviality over the actual candidates is equivalent to every such candidate being valid. The literal C2 class meets this condition. This also shows why using inconsistent antecedents to get AC2′ in an unrestricted Lewis structure cannot by itself establish L2.

Thus the largest row by inclusion that is **nontrivial in C1 is W5 itself**. There is no triviality boundary just above it inside this grid. In literal C2, W3 is the only nontrivial row in the stated sense: its witness set is empty and it returns no causes, including for actual χ,ψ in the fixture.

## Independent computation

Both programs consume the same model descriptions and queries. Neither consumes the expected answers. The direct program solves intervened equations in topological order. It generates W1/W2 by subsets of the actual-true literals and W3 by each legal guard. For each formula it stores both its truth set and its syntactic occurrence set. It compares truth sets on all legal valuations for strict implication. In the ternary W2 test the seven true signed literals have 128 subsets, reducing to 16 distinct truth-set/occurrence pairs. An actual-true weakening must be generated because it is entailed by the actual candidate. The direct program evaluates Lewis arrows by scanning R for strictly closer antecedent states. [Direct evaluator](artifacts/direct.py)

The relational program enumerates completed valuations v, computing the coordinates D(v) whose equations they violate. For an intervention fixing coordinates J to v there, v is its solution iff D(v)⊆J. Sufficiency follows by satisfying all remaining equations and recursiveness gives uniqueness. For HP, a losing v is attainable iff every violated coordinate outside the candidate has its actual value at v: freeze exactly those coordinates. For abstract Boolean arrows, check that v falsifies the candidate, satisfies the witness, and every violated coordinate is mentioned. W2 witnesses here are Cartesian products of allowed value sets per coordinate. A mentioned, genuinely multivalued coordinate allows precisely a proper subset containing its actual value; exclude the complement by negative equalities. A singleton coordinate can be explicitly mentioned while remaining unrestricted. The unmentioned case is stored separately. This generates all and only the required rectangles. The program computes Lewis minima by predecessor sets. It shares no solver, formula generator or minimality code with the direct program. [Relational evaluator](artifacts/relational.py)

For W4 the first evaluator can stop once it verifies an explicit witness and a strict weakening with its witness. The second derives the verdict from the single-excluded-valuation criterion proved above. For W5,C1 the first verifies the two positive clauses, and the second constructs a Boolean weakening by excluding just one losing valuation. Both certify a negative verdict for the entire language. For W5,C2 the validity of the candidate and the empty antecedent certify the positive verdict. These W5 procedures have the scope of the supplied certificates. The exhaustive W2 checks use no certificate shortcut. [Exact inputs](artifacts/cases.json) · [Hand-computed certificates](artifacts/expected.json)

The original comparison used Python 3 and separate processes for the two evaluators. The inputs, expected clause triples and recorded output are included here.

Exact replay output below. The three bits on each side give AC1, AC2, AC3 in order, with primes on the right. A cause requires all three bits.

```text
T1-rock-ST          111/111
T1-rock-BT          101/101
T2-legal            101/101
rock-one-clause     101/111
rock-full-W4        101/110
ternary-A-W1        111/111
ternary-B-W1        101/101
ternary-A-W2        111/110
ternary-B-W2        101/111
ternary-A-W3        111/110
ternary-A-W4        111/110
ternary-A-W5        111/110
padding-W1          110/111
padding-W2          110/111
padding-W3          110/111
padding-W4          110/111
one-W1              101/111
one-W2              101/111
one-W4              101/111
one-W5              101/111
PASS 20 hand-checked queries, two independent evaluators, 96 binary regression queries, 2 corruption checks
```
