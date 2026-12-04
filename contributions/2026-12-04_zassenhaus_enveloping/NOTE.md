# Cycle #373: The Noetherian Property for Enveloping Algebras in Positive Characteristic (`arXiv:2612.05244`)

- **arXiv ID:** `2612.05244` (`math.RA`, `math.RT`)
- **Authors:** Joel Summerfield, Lewis Topley
- **Contribution ID:** `contributions/2026-12-04_zassenhaus_enveloping`
- **Target Theorem Milestone:** `6,420 / 6,420` cumulative machine-checked Lean 4.36.0 theorems

## Summary of Audited Claims & Exact Verifications

1. **Exact Non-Commutative Modular PBW Arithmetic & Zassenhaus $p$-Subalgebra (`Lemmas jacobson, Asubalg`, `Props. freshmanformula, Main Proposition v2`):**
   - Implemented exact non-commutative PBW-canonical multiplication over $\mathbb{F}_p$ ($p \in \{2, 3, 5\}$) for truncated graded Lie algebras $W_+ / W_{>\max}$ and directly verified Jacobson's binomial commutator expansion (`11` pairs), Zassenhaus brackets $[x^{p^a}, y^{p^b}] = -\operatorname{ad}(x)^{p^a-1}\operatorname{ad}(y)^{p^b}(x) \in L$, $\operatorname{ad}(x^{p^a}) = \operatorname{ad}(x)^{p^a}$, and Freshman's Dream filtration reductions $(X + Y)^p - X^p - Y^p \in \mathrm{F}_{p-1}A$ (`42` checks).
   - Explicitly computed exact $\mathbb{F}_p$ nullspaces $\operatorname{Ker}(\operatorname{ad}_m)$ on $A_m$ (`Corollary dimensionlem-corollary`: $\dim A_k = \sum_{j=0}^k \dim L_{p^j}$, `9` dimension checks) and verified every kernel element commutes identically with all homogeneous generators (`9` central checks).
2. **Commutative Monoid Homomorphism Dichotomy (`Lemma non-injective monoid homomorphisms`):**
   - Exhaustively verified across `228` monoid homomorphisms $\psi : \mathbb{N} \to \Gamma$ in tail+period monoids $\mathrm{M}(r,d)$ that non-injectivity $\iff \exists n \ge 1, \psi(n) \in \mathrm{P}_1(\Gamma) \iff \exists n \ge 1, \psi(n) + \psi(n) = \psi(n)$, auditing the constructive idempotent witness $b - j$ (`186` non-injective homomorphisms).
3. **Exact Rational Polylogarithmic Staircase & Mathieu Shift (`Theorem Polylogarithmic Growth`, `Prop. Mathieu-equivalent`):**
   - Verified `120` exact `Fraction` Faulhaber integral bounds $\frac{1}{\mu+1} n^{\mu+1} \le \sum_{k=1}^n k^\mu$ ($\mu = 0\dots 4$), `12` signomial tail dominance thresholds, and `90` Mathieu convolution window shift identities `[-M_0, M_0] <-> [-2 M_0, 0]`.

## Artifacts & Checks
- Python verifier: [verify_zassenhaus_enveloping.py](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-04_zassenhaus_enveloping/verify_zassenhaus_enveloping.py) (`python -W error`, pure stdlib exact $\mathbb{F}_p$/`Fraction`, zero floats)
- JSON certificate: [cert_zassenhaus_enveloping.json](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-04_zassenhaus_enveloping/cert_zassenhaus_enveloping.json)
- Lean 4.36.0 proof: [ZassenhausEnvelopingNoetherian.lean](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-04_zassenhaus_enveloping/ZassenhausEnvelopingNoetherian.lean) (`20` theorems, `lean -DwarningAsError=true`, zero `sorry`, zero warnings, zero `Classical.choice`)
