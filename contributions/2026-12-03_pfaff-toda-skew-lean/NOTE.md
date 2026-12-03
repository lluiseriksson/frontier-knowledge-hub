# Multiple Skew Orthogonality of Mixed Type and the Multicomponent Pfaff-Toda Hierarchy: Constructive Lean 4 Universal Alternating Skew-Form Diagonal Vanishing (B u u = 0) & 2x2 Pfaffian det = Pf^2 Identity

- **Original Paper:** Manuel Manas, [arXiv:2612.00619](https://arxiv.org/abs/2612.00619)
- **Date (UTC):** 2026-12-03T17:03:42Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`04778c4b3260b954`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_pfaff_toda_skew.py`](src/verify_pfaff_toda_skew.py), [`lean/PfaffTodaSkew.lean`](lean/PfaffTodaSkew.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Manuel Manas ([arXiv:2612.00619](https://arxiv.org/abs/2612.00619), *Multiple Skew Orthogonality of Mixed Type and the Multicomponent Pfaff-Toda Hierarchy*) construct mixed-type multiple skew-orthogonal polynomials with strict Pfaffian bounds, positive bidiagonal factorizations, and multicomponent Pfaff-Toda flows.

## Our Verified Contribution

1. **Universal Alternating Skew-Form Diagonal Vanishing (B u u = 0) & 2x2 Pfaffian det = Pf^2 Identity (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q 4x4 Skew-Symmetric det(A) == Pf(A)^2 Audit (Python `0/0/0`, `04778c4b3260b954`):** exact-Q/integer verification.
