# MOTSR: Learning Multi-Order Temporal Dynamics with Spatial Residuals for Generalizable AI-Generated Video Detection: Constructive Lean 4 Universal Second-Order Temporal Difference Telescoping proving that for any 4 consecutive integer frame features `x0, x1, x2, x3`, the sum of second-order differences `((x2 - x1) - (x1 - x0)) + ((x3 - x2) - (x2 - x1))` equals endpoint velocity jump `(x3 - x2) - (x1 - x0)`

- **Original Paper:** Hang Wang, Chao Shen, [arXiv:2612.04851](https://arxiv.org/abs/2612.04851)
- **Date (UTC):** 2026-12-04T18:59:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8567a8c01e3a3132`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_motsr_vid_det.py`](src/verify_motsr_vid_det.py), [`lean/MotsrVidDet.lean`](lean/MotsrVidDet.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hang Wang, Chao Shen ([arXiv:2612.04851](https://arxiv.org/abs/2612.04851), *MOTSR: Learning Multi-Order Temporal Dynamics with Spatial Residuals for Generalizable AI-Generated Video Detection*) study MOTSR: Learning Multi-Order Temporal Dynamics with Spatial Residuals for Generalizable AI-Generated Video Detection.

## Our Verified Contribution

1. **Universal Second-Order Temporal Difference Telescoping proving that for any 4 consecutive integer frame features `x0, x1, x2, x3`, the sum of second-order differences `((x2 - x1) - (x1 - x0)) + ((x3 - x2) - (x2 - x1))` equals endpoint velocity jump `(x3 - x2) - (x1 - x0)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MOTSR Multi-Order Temporal Difference Telescoping Identity) (Python `0/0/0`, `8567a8c01e3a3132`):** exact-Q/integer verification.
