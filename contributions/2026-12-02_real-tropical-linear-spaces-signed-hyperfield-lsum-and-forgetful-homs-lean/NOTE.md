# The Topology of Real Tropical Linear Spaces (`arXiv:2612.01369`): Signed Tropical Hyperfield `ST`, Left-Sum Algebra `(V2)`, Reversibility & Commutative Forgetful Homomorphisms

- **Original Paper:** Jorge Alberto Olarte, Felipe Rincón & Ben Smith, *"The Topology of Real Tropical Linear Spaces"*, [arXiv:2612.01369](https://arxiv.org/abs/2612.01369) (2026) (building on Bowler & Pendavingh 2026, Theorem 42).
- **Attribution & Scope:** The signed tropical hyperfield $\mathbb{ST}$, the commutative diagram of forgetful homomorphisms (`cd:homomorphisms`), the covector axiomatization `(V0)–(V3)` via the left sum $\boxplus_L$, and Example `ex:covector` are from Olarte, Rincón & Smith (`arXiv:2612.01369`) and Bowler & Pendavingh (2026). Our contribution is a constructive, zero-`Classical.choice` Lean 4.36.0 formalization of the full left-sum algebra, hyperaddition commutativity and reversibility, forgetful hyperfield homomorphisms $\mathbb{ST} \to \mathbb{T}, \mathbb{S} \to \mathbb{K}$, and the `ex:covector` certificate, paired with an exhaustive `1,331`-triple zero-float Python verification including exact Laurent-series signed-valuation checks.

## Verified Results

1. **Left-Sum Algebra for Covector Axiom `(V2)` (`st_lsum_algebra`):**
   Constructively proves over ALL $x, y, z \in \mathbb{ST} = \{-\infty\} \cup (\{\pm 1\} \times \mathbb{Z})$ that the single-valued left sum $x \boxplus_L y$ always lies in the hyperaddition $x \boxplus y$, is idempotent ($x \boxplus_L x = x$), has two-sided identity $-\infty$, and is **associative** ($(x \boxplus_L y) \boxplus_L z = x \boxplus_L (y \boxplus_L z)$).
2. **Hyperaddition Commutativity & Reversibility (`st_hyperadd_comm_and_reversibility`):**
   Constructively proves $z \in x \boxplus y \iff z \in y \boxplus x$ and the hyperfield reversibility axiom $z \in x \boxplus y \iff x \in z \boxplus (-y)$ for ALL $x, y, z \in \mathbb{ST}$.
3. **Commutative Diagram of Forgetful Homomorphisms (`cd:homomorphisms` — `st_forgetful_homomorphisms_commute`):**
   Constructively proves $\mathrm{toK}_T \circ \mathrm{toT} = \mathrm{toK}_S \circ \mathrm{toS}$ and hyperaddition homomorphism inclusion $z \in x \boxplus_{\mathbb{ST}} y \implies z^{\mathbb{T}} \in x^{\mathbb{T}} \boxplus_{\mathbb{T}} y^{\mathbb{T}} \land z^{\mathbb{S}} \in x^{\mathbb{S}} \boxplus_{\mathbb{S}} y^{\mathbb{S}}$ for ALL $x, y, z \in \mathbb{ST}$.
4. **Example `ex:covector` Certificate (`st_ex_covector_V2_V3_cert`):**
   Verifies `D = sval(d)`, `F = sval(f)`, `E = D ⊞_L F`, and `(V3)` cancellation `H_3 ∈ D ⊞ F` with `(H_3)_3 = -∞` in Lean 4 (`[propext]` only, `0 Classical.choice`) and via exact Laurent polynomials in pure-`ℚ` Python (`(1-ε)d + εf` for `ε = 1/10, 1/100, 1/1000` and `d + f`), alongside exhaustive `1,331`-triple associativity & `121`-pair homomorphism audits.

## Reproducibility

- **Python (`0/0/0` AST audit, `SHA256-16: c3e7328b4a12f65e`):**
  ```bash
  python -W error src/verify_real_tropical_hyperfield.py
  ```
- **Lean 4.36.0 (`4/4` theorems, `0 Classical.choice`, `0 sorry`, `0 warnings`):**
  ```bash
  lean -DwarningAsError=true lean/RealTropicalHyperfield.lean
  ```
