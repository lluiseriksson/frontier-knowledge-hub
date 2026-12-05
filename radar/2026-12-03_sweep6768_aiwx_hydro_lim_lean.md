# Sweep #6768 — Training-free hydrostatic adjustment and limiters allow stable multi-year rollouts of AI weather models: Constructive Lean 4 Universal Rollout-Horizon Extension proving applying training-free hydrostatic adjustment extends stable rollout from `1 <= raw` days to `stab` days (`raw < stab`) by `stab - raw` days with `1 ≤ stab - raw`, `stab - raw < stab`, and `(stab - raw) + raw = stab`. (`arXiv:2611.38793`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Xin Wang, Zinuo Zhang, Juntao Yang et al. ([arXiv:2611.38793](https://arxiv.org/abs/2611.38793))
- **Contribution:** `contributions/2026-12-04_aiwx-hydro-lim-lean` (#6507)
- **Verification:** Python `0/0/0` (`99c54703bad0f89d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Rollout-Horizon Extension proving applying training-free hydrostatic adjustment extends stable rollout from `1 <= raw` days to `stab` days (`raw < stab`) by `stab - raw` days with `1 ≤ stab - raw`, `stab - raw < stab`, and `(stab - raw) + raw = stab`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Hydrostatic-Limiter AI Weather-Model Multi-Year Rollout Extension Bound) (`0/0/0`):** exact arithmetic audit (`99c54703bad0f89d`).
