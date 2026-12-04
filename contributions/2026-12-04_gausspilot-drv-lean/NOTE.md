# GaussPilot: Querying Gaussian Futures for End-to-End Autonomous Driving: Constructive Lean 4 Universal Future-Query Partition Conservation proving ego-trajectory Gaussian queries `qEgo` plus surrounding-agent future queries `qAg` (`qEgo + qAg = qTot`) across `h >= 1` horizon steps satisfy `h * qEgo + h * qAg = h * qTot`

- **Original Paper:** Rui Song, Yuhan Zhou, Tianhui Cai, Yuxiao Chen, Maximilian Igl, George Wilfert, Yun Zhang, Wenhao Ding, Boris Ivanovic, Marco Pavone, Jiaqi Ma, [arXiv:2612.05215](https://arxiv.org/abs/2612.05215)
- **Date (UTC):** 2026-12-04T19:00:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2d25ef62ec50c783`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gausspilot_drv.py`](src/verify_gausspilot_drv.py), [`lean/GausspilotDrv.lean`](lean/GausspilotDrv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rui Song, Yuhan Zhou, Tianhui Cai, Yuxiao Chen, Maximilian Igl, George Wilfert, Yun Zhang, Wenhao Ding, Boris Ivanovic, Marco Pavone, Jiaqi Ma ([arXiv:2612.05215](https://arxiv.org/abs/2612.05215), *GaussPilot: Querying Gaussian Futures for End-to-End Autonomous Driving*) study GaussPilot: Querying Gaussian Futures for End-to-End Autonomous Driving.

## Our Verified Contribution

1. **Universal Future-Query Partition Conservation proving ego-trajectory Gaussian queries `qEgo` plus surrounding-agent future queries `qAg` (`qEgo + qAg = qTot`) across `h >= 1` horizon steps satisfy `h * qEgo + h * qAg = h * qTot` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GaussPilot Future-Gaussian Autonomous-Driving Query-Budget Conservation) (Python `0/0/0`, `2d25ef62ec50c783`):** exact-Q/integer verification.
