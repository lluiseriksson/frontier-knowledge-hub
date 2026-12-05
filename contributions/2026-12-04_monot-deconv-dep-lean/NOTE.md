# Deconvolution under Monotonicity Assumptions for Dependent Data: Constructive Lean 4 Universal Isotonic-Step Variation Identity proving non-decreasing deconvolved estimates `y0 <= y1 <= y2` preserve endpoint monotonicity `y0 <= y2` with exact total variation `(y1 - y0) + (y2 - y1) = y2 - y0`

- **Original Paper:** Dragi Anevski, [arXiv:2612.04569](https://arxiv.org/abs/2612.04569)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0522aa6ab9581616`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_monot_deconv_dep.py`](src/verify_monot_deconv_dep.py), [`lean/MonotDeconvDep.lean`](lean/MonotDeconvDep.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dragi Anevski ([arXiv:2612.04569](https://arxiv.org/abs/2612.04569), *Deconvolution under Monotonicity Assumptions for Dependent Data*) study Deconvolution under Monotonicity Assumptions for Dependent Data.

## Our Verified Contribution

1. **Universal Isotonic-Step Variation Identity proving non-decreasing deconvolved estimates `y0 <= y1 <= y2` preserve endpoint monotonicity `y0 <= y2` with exact total variation `(y1 - y0) + (y2 - y1) = y2 - y0` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Dependent-Data Isotonic Deconvolution Monotone-Variation Law) (Python `0/0/0`, `0522aa6ab9581616`):** exact-Q/integer verification.
