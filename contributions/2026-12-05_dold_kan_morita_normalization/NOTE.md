# Dold-Kan Correspondences via Morita Normalization (arXiv:2610.28138)

- **Author:** Florian Warg (TU Dresden)
- **Core Results:**
  - **Abstract Dold-Kan via Morita Normalization (`Theorem thm:abstract-dk`):** For any `k[Delta_max]`-ring `C`, constructs a Morita-equivalent normalized category `N(C)` functorially (`Ring_{k[Delta_max]} -> Ring_{N(k[Delta_max])}` equivalence) extending Lyubashenko's and Getzler's idempotent projector approach.
  - **Crossed Simplicial Groups & Self-Duality (`Theorem thm:rank-thm`, `thm:dim-one-classification`):** Derives a hom-module rank formula from nondegenerate simplices of `G`, proves `(Delta G)^{op} ~ Delta G` precisely when its simplicial automorphism set has dimension one, and recovers Dwyer-Kan correspondences for duplicial, paracyclic, and `N`-cyclic modules.
- **Verification:** `verify_dold_kan_morita_normalization.py` + `DoldKanMoritaNormalization.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).
