# Bridging the Data and Model Granularity Gap Utilizing Optimization and Hybrid Co-Simulation: Constructive Lean 4 Universal multi-rate co-simulation refinement theorem (`K ≥ 2`, `dt > 0`, `Tmac = K * dt`)

- **Original Paper:** Alexander Kocher, Luc Janecke, Arjun Kumar Madhusoodhanan, Julian Hoffmann, Hüseyin K. Çakmak, Veit Hagenmeyer, [arXiv:2612.03465](https://arxiv.org/abs/2612.03465)
- **Date (UTC):** 2026-12-03T22:41:39Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`509d41e7ff36c4d4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_grid_cosim_step.py`](src/verify_grid_cosim_step.py), [`lean/GridCosimStep.lean`](lean/GridCosimStep.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alexander Kocher, Luc Janecke, Arjun Kumar Madhusoodhanan, Julian Hoffmann, Hüseyin K. Çakmak, Veit Hagenmeyer ([arXiv:2612.03465](https://arxiv.org/abs/2612.03465), *Bridging the Data and Model Granularity Gap Utilizing Optimization and Hybrid Co-Simulation*) study Bridging the Data and Model Granularity Gap Utilizing Optimization and Hybrid Co-Simulation.

## Our Verified Contribution

1. **Universal multi-rate co-simulation refinement theorem (`K ≥ 2`, `dt > 0`, `Tmac = K * dt`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Hybrid Power-Grid Co-Simulation Granularity: Multi-Rate Sub-Step Synchronization) (Python `0/0/0`, `509d41e7ff36c4d4`):** exact-Q/integer verification.
