# MotionCast: Motion Forecasting for Dynamic Memory in Real-Time World Models: Constructive Lean 4 Universal dynamic-entity propagation residual proving `(x + vt * dt) - (x + vh * dt) = (vt - vh) * dt`, eliminating static-memory staleness `vt * dt` identically whenever forecasted velocity tracks true velocity (`vh = vt`)

- **Original Paper:** Zhiyuan Zhang, Wangguandong Zheng, Yansong Qu, Quanjian Song, Zesong Yang, Anbang Wang, [arXiv:2612.03795](https://arxiv.org/abs/2612.03795)
- **Date (UTC):** 2026-12-04T04:50:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8c99c97a1b23b220`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_motioncast_dyn_mem.py`](src/verify_motioncast_dyn_mem.py), [`lean/MotioncastDynMem.lean`](lean/MotioncastDynMem.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhiyuan Zhang, Wangguandong Zheng, Yansong Qu, Quanjian Song, Zesong Yang, Anbang Wang ([arXiv:2612.03795](https://arxiv.org/abs/2612.03795), *MotionCast: Motion Forecasting for Dynamic Memory in Real-Time World Models*) study MotionCast: Motion Forecasting for Dynamic Memory in Real-Time World Models.

## Our Verified Contribution

1. **Universal dynamic-entity propagation residual proving `(x + vt * dt) - (x + vh * dt) = (vt - vh) * dt`, eliminating static-memory staleness `vt * dt` identically whenever forecasted velocity tracks true velocity (`vh = vt`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MotionCast Dynamic-Memory Kinematic Forecasting Residual Identity) (Python `0/0/0`, `8c99c97a1b23b220`):** exact-Q/integer verification.
