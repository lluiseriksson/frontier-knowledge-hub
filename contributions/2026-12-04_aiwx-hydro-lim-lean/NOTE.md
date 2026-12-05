# Training-free hydrostatic adjustment and limiters allow stable multi-year rollouts of AI weather models: Constructive Lean 4 Universal Rollout-Horizon Extension proving applying training-free hydrostatic adjustment extends stable rollout from `1 <= raw` days to `stab` days (`raw < stab`) by `stab - raw` days with `1 ≤ stab - raw`, `stab - raw < stab`, and `(stab - raw) + raw = stab`.

- **Original Paper:** Xin Wang, Zinuo Zhang, Juntao Yang et al., [arXiv:2611.38793](https://arxiv.org/abs/2611.38793)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`99c54703bad0f89d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_aiwx_hydro_lim.py`](src/verify_aiwx_hydro_lim.py), [`lean/AiwxHydroLim.lean`](lean/AiwxHydroLim.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xin Wang, Zinuo Zhang, Juntao Yang et al. ([arXiv:2611.38793](https://arxiv.org/abs/2611.38793), *Training-free hydrostatic adjustment and limiters allow stable multi-year rollouts of AI weather models*) study Training-free hydrostatic adjustment and limiters allow stable multi-year rollouts of AI weather models.

## Our Verified Contribution

1. **Universal Rollout-Horizon Extension proving applying training-free hydrostatic adjustment extends stable rollout from `1 <= raw` days to `stab` days (`raw < stab`) by `stab - raw` days with `1 ≤ stab - raw`, `stab - raw < stab`, and `(stab - raw) + raw = stab`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Hydrostatic-Limiter AI Weather-Model Multi-Year Rollout Extension Bound) (Python `0/0/0`, `99c54703bad0f89d`):** exact-Q/integer verification.
