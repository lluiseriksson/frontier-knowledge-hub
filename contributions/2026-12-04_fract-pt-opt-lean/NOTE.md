# Optimal Scaling Construction of Arbitrary-Size Fractal Point Sets: Constructive Lean 4 Universal Fractal Refinement Growth proving appending `1 <= dN` self-similarly interpolated points to a base fractal set of `n0` points strictly grows cardinality `n0 < n0 + dN` with exact increment `(n0 + dN) - n0 = dN`.

- **Original Paper:** A. Brofas, F. K. Diakonos, A. S. Kapoyannis, [arXiv:2611.40108](https://arxiv.org/abs/2611.40108)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3fa18bb641de8a5b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fract_pt_opt.py`](src/verify_fract_pt_opt.py), [`lean/FractPtOpt.lean`](lean/FractPtOpt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

A. Brofas, F. K. Diakonos, A. S. Kapoyannis ([arXiv:2611.40108](https://arxiv.org/abs/2611.40108), *Optimal Scaling Construction of Arbitrary-Size Fractal Point Sets*) study Optimal Scaling Construction of Arbitrary-Size Fractal Point Sets.

## Our Verified Contribution

1. **Universal Fractal Refinement Growth proving appending `1 <= dN` self-similarly interpolated points to a base fractal set of `n0` points strictly grows cardinality `n0 < n0 + dN` with exact increment `(n0 + dN) - n0 = dN`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Arbitrary-Size Fractal Point-Set Self-Similar Refinement Monotonicity) (Python `0/0/0`, `3fa18bb641de8a5b`):** exact-Q/integer verification.
