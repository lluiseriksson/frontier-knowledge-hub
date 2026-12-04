# An AI-based Detector Simulation and Reconstruction Model for the CLAS12 Detector at JLab: Constructive Lean 4 Universal Surrogate-Detector Speedup Bound proving positive wall-clock savings `saved >= 1` under `tAi + saved = tFull` guarantees `tAi < tFull`

- **Original Paper:** Tyler Hellstern, Benjamin Nachman, Anselm Vossen, Dmitrii Kobylianskii, [arXiv:2612.00184](https://arxiv.org/abs/2612.00184)
- **Date (UTC):** 2026-12-04T12:06:50Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6b4efdcf77e1cc03`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_clas12_ai_det.py`](src/verify_clas12_ai_det.py), [`lean/Clas12AiDet.lean`](lean/Clas12AiDet.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tyler Hellstern, Benjamin Nachman, Anselm Vossen, Dmitrii Kobylianskii ([arXiv:2612.00184](https://arxiv.org/abs/2612.00184), *An AI-based Detector Simulation and Reconstruction Model for the CLAS12 Detector at JLab*) study An AI-based Detector Simulation and Reconstruction Model for the CLAS12 Detector at JLab.

## Our Verified Contribution

1. **Universal Surrogate-Detector Speedup Bound proving positive wall-clock savings `saved >= 1` under `tAi + saved = tFull` guarantees `tAi < tFull` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CLAS12 AI-Based Detector Simulation Runtime Savings Bound) (Python `0/0/0`, `6b4efdcf77e1cc03`):** exact-Q/integer verification.
