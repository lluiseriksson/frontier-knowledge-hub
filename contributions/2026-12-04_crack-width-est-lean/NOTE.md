# A Deep Learning Benchmark of Geometric Crack-Width Estimators for Concrete Inspection: Constructive Lean 4 Universal Pixel-to-Physical Calibration Monotonicity proving any calibrated positive pixel-pitch factor `s >= 1` preserves crack-width ordering `p1 <= p2 -> p1 * s <= p2 * s` and amplifies strict widening `p1 < p2 -> p1 * s < p2 * s`

- **Original Paper:** Maxime Vial, Uriel Martinez-Hernandez, Alejandro Jiménez Rios, Ulises Tronco Jurado, [arXiv:2612.05555](https://arxiv.org/abs/2612.05555)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e270a513fe9a42c9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_crack_width_est.py`](src/verify_crack_width_est.py), [`lean/CrackWidthEst.lean`](lean/CrackWidthEst.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Maxime Vial, Uriel Martinez-Hernandez, Alejandro Jiménez Rios, Ulises Tronco Jurado ([arXiv:2612.05555](https://arxiv.org/abs/2612.05555), *A Deep Learning Benchmark of Geometric Crack-Width Estimators for Concrete Inspection*) study A Deep Learning Benchmark of Geometric Crack-Width Estimators for Concrete Inspection.

## Our Verified Contribution

1. **Universal Pixel-to-Physical Calibration Monotonicity proving any calibrated positive pixel-pitch factor `s >= 1` preserves crack-width ordering `p1 <= p2 -> p1 * s <= p2 * s` and amplifies strict widening `p1 < p2 -> p1 * s < p2 * s` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Geometric Concrete Crack-Width Calibration Monotonicity) (Python `0/0/0`, `e270a513fe9a42c9`):** exact-Q/integer verification.
