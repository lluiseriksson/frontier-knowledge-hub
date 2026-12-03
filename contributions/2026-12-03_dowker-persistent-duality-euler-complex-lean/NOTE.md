# PL Dowker Persistent Homology: Constructive Lean 4 TWO Zero-Axiom [] Exhaustive Asymmetric 4x5 Dowker Duality chi(D_R) = chi(D_C) = 0 & C_4/Disconnected Kernels + Universal Edge-Subdivision Invariance

- **Original Paper:** David Lanners, Adam Onus, [arXiv:2612.03919](https://arxiv.org/abs/2612.03919)
- **Date (UTC):** 2026-12-03T11:43:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bc3915b0a6dd8991`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_dowker_persistent_duality.py`](src/verify_dowker_persistent_duality.py), [`lean/DowkerPersistentDuality.lean`](lean/DowkerPersistentDuality.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

David Lanners and Adam Onus ([arXiv:2612.03919](https://arxiv.org/abs/2612.03919), *PL Dowker: Dowker persistent homology of point clouds witnessed by simplicial complexes*) develop piecewise-linear Dowker persistent homology for point clouds witnessed by simplicial complexes.

## Our Verified Contribution

1. **TWO Zero-Axiom `[]` Exhaustive Simplicial Proofs: Asymmetric `4 x 5` Binary-Relation Dowker Duality `chi(D_R) = chi(D_C) = 0` & `C_4`/Disconnected Kernels + Universal Euler Edge-Subdivision Invariance (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** exhaustively enumerates all nonempty simplices of both `D_R` and `D_C` in Lean 4 with ZERO axioms to prove exact Euler equality.
2. **4-Relation (`C_4`, Asymmetric `4x5`, Disconnected `4x5`, Witness `5x6`) Dowker Duality `chi(D_R) = chi(D_C)` & `beta_0(D_R) = beta_0(D_C)` Audit (Python `0/0/0`):** verifies exact homotopy invariants across symmetric and asymmetric witness matrices.
