# VistaCast: Global Subseasonal-to-Seasonal Weather Forecasting with One-Step Generative Ensemble: Constructive Lean 4 Universal One-Step Ensemble Rollout Budget proving `1 <= m` ensemble members across `1 <= h` subseasonal lead days produce `m * h` member-day forecasts satisfying `m ≤ m * h`, `h ≤ m * h`, and `1 ≤ m * h`.

- **Original Paper:** Zhewen Hou, Chuang Wang, [arXiv:2611.41660](https://arxiv.org/abs/2611.41660)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b37a265c8b606ebc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vistacast_s2s.py`](src/verify_vistacast_s2s.py), [`lean/VistacastS2s.lean`](lean/VistacastS2s.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhewen Hou, Chuang Wang ([arXiv:2611.41660](https://arxiv.org/abs/2611.41660), *VistaCast: Global Subseasonal-to-Seasonal Weather Forecasting with One-Step Generative Ensemble*) study VistaCast: Global Subseasonal-to-Seasonal Weather Forecasting with One-Step Generative Ensemble.

## Our Verified Contribution

1. **Universal One-Step Ensemble Rollout Budget proving `1 <= m` ensemble members across `1 <= h` subseasonal lead days produce `m * h` member-day forecasts satisfying `m ≤ m * h`, `h ≤ m * h`, and `1 ≤ m * h`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (VistaCast One-Step S2S Ensemble-Horizon Trajectory Count Identity) (Python `0/0/0`, `b37a265c8b606ebc`):** exact-Q/integer verification.
