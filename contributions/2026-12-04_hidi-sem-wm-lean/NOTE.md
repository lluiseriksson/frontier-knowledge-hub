# HiDi: Long-Horizon World Model Pretraining in High-Dimensional Semantic Space: Constructive Lean 4 Universal Long-Horizon Rollout Drift Monotonicity proving that lowering per-step semantic prediction error `e1 <= e2` across horizon `h` guarantees cumulative rollout drift `h * e1 <= h * e2`

- **Original Paper:** Mirlan Karimov, Boyang Zheng, Julian Wiederer, Marc Pollefeys, [arXiv:2612.04834](https://arxiv.org/abs/2612.04834)
- **Date (UTC):** 2026-12-04T18:59:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f95f01cc727f5ec4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hidi_sem_wm.py`](src/verify_hidi_sem_wm.py), [`lean/HidiSemWm.lean`](lean/HidiSemWm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mirlan Karimov, Boyang Zheng, Julian Wiederer, Marc Pollefeys ([arXiv:2612.04834](https://arxiv.org/abs/2612.04834), *HiDi: Long-Horizon World Model Pretraining in High-Dimensional Semantic Space*) study HiDi: Long-Horizon World Model Pretraining in High-Dimensional Semantic Space.

## Our Verified Contribution

1. **Universal Long-Horizon Rollout Drift Monotonicity proving that lowering per-step semantic prediction error `e1 <= e2` across horizon `h` guarantees cumulative rollout drift `h * e1 <= h * e2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (HiDi Long-Horizon Semantic World-Model Cumulative Drift Bound) (Python `0/0/0`, `f95f01cc727f5ec4`):** exact-Q/integer verification.
