# Null Infinity as an Expanding Horizon (BMS / gBMS / BMSW Symmetry Groups): Constructive Lean 4 Universal Witt & Primary-Module Mixed Jacobi Identities + Zero-Axiom [] h=-1/2 Kernel

- **Original Paper:** Antoine Rignon-Bret & Simone Speziale, [arXiv:2612.04252](https://arxiv.org/abs/2612.04252)
- **Date (UTC):** 2026-12-03T09:22:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f45d06481023d334`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_bms_null_infinity_symmetry.py`](src/verify_bms_null_infinity_symmetry.py), [`lean/BMSNullInfinitySymmetry.lean`](lean/BMSNullInfinitySymmetry.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Antoine Rignon-Bret and Simone Speziale ([arXiv:2612.04252](https://arxiv.org/abs/2612.04252), *Null infinity as an expanding horizon: symmetry groups and the comparison with physical null hypersurfaces*) systematically derive BMS, gBMS, and BMSW asymptotic symmetry groups for time-dependent conformal completions of null infinity.

## Our Verified Contribution

1. **Universal Witt Superrotation Jacobi Identity, Universal BMS/BMSW Primary-Module Mixed Jacobi Identity & Zero-Axiom `[]` `h = -1/2` Supertranslation Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves the Witt Jacobi identity across all integer modes `(m, n, p)`, proves the semidirect-product mixed Jacobi identity for arbitrary weight `w = 1 - h`, and certifies the `125`-triple half-integer `h = -1/2` BMS supertranslation Jacobi law with zero axioms.
2. **729-Triple Witt, 5-Weight BMS Mixed Jacobi & 343-Triple BMSW Weyl-Supertranslation Audit (Python `0/0/0`):** verifies `sl_2(C)` Lorentz closure and full BMSW Weyl-rescaling mixed Jacobi identities.
