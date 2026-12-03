# Common-Refinement Theory for Binary Ideal Sequences (Cyclic Hadamard Difference Sets): Constructive Lean 4 All-t Design Law, Zero-Axiom [] Ruled-Out Baumert-Gordon Periods & Quotient Moment Conservation

- **Original Paper:** Xiaojun Zhang & Ziyi Huang, [arXiv:2612.03150](https://arxiv.org/abs/2612.03150)
- **Date (UTC):** 2026-12-03T05:43:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3e566874d289a7ac`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_binary_ideal_common_refinement.py`](src/verify_binary_ideal_common_refinement.py), [`lean/BinaryIdealCommonRefinement.lean`](lean/BinaryIdealCommonRefinement.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiaojun Zhang and Ziyi Huang ([arXiv:2612.03150](https://arxiv.org/abs/2612.03150), *Common-Refinement Theory for Quotient Compressions of Binary Ideal Sequences*) develop a common-refinement obstruction theory for cyclic Hadamard difference sets via nonnegative integer projection matrices between affine multiplier-orbit quotient compressions, ruling out three of the seven open Baumert-Gordon periods below `10,000`: `v = 9215, 8835, 9135`.

## Our Verified Contribution

1. **All-`t` Cyclic Hadamard Design Law, Zero-Axiom `[]` Ruled-Out Baumert-Gordon Factorizations & Exact Quotient Moment Conservation (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) universal cyclic Hadamard identity `k*(k - 1) = lam*(v - 1)` and `k + (v - 1)*lam = k^2` for ALL `t >= 1` (`v = 4t - 1, k = 2t - 1, lam = t - 1`); (b) **ZERO-AXIOM `[]`** exact verification of all three ruled-out Baumert-Gordon periods `9215 = 5*19*97 = 19*485 = 4*48^2 - 1`, `8835 = 3*5*19*31 = 4*47^2 - 1`, and `9135 = 9*5*7*29 = 4*2284 - 1`; and (c) universal quotient-compression moment conservation `(k + (m - 1)*lam) + (d - 1)*(m*lam) = k + (d*m - 1)*lam` for ALL divisor factorizations `v = d * m`!
2. **Explicit Cyclic Hadamard Difference Sets (`v = 7, 15, 31, 35`), CRT Binary Refinements & Gale-Ryser Obstruction Audit (Python `0/0/0`):** Verifies ideal periodic autocorrelation and all quotient-compression laws on Paley (`v=7, 31`), Singer (`v=15`), and Stanton-Sprott twin-prime (`v=35`) difference sets, constructs explicit `3x5` and `5x7` CRT binary common-refinement matrices, and exhibits a clean Gale-Ryser binary-image obstruction witness.
