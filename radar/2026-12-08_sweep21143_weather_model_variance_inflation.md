# Sweep #21143 — Physics-guided mechanistic weight editing: Resolving dynamical mismatches in AI weather models with LLMs (`arXiv:2612.11187`, Cycle #2246)

- **Date:** 2026-12-08
- **Paper:** *Physics-guided mechanistic weight editing: Resolving dynamical mismatches in AI weather models with LLMs*, `arXiv:2612.11187` (`AI Weather Mechanistic Editing & ERA5 Statistics (cs.LG, physics.ao-ph)`)
- **Contribution:** [#19182 — `contributions/2026-12-08_weather_model_variance_inflation/NOTE.md`](../contributions/2026-12-08_weather_model_variance_inflation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-21173` | **Verifier SHA-256:** `10ab74a5e81b717d900d243233aaaa3819e89f6445f51ae921c7e98c065d05b6`
- **Verification:** **CLEAN PASS** — `python -W error verify_weather_model_variance_inflation.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true WeatherModelVarianceInflation.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q ERA5 out-of-sample anomaly prediction checks confirming baseline variance floor and non-negative studentized z^2
- Formalized 20 Init-only Lean 4.36.0 theorems including varInflNum_ge_base, varInflNum_reflect, and varInflNum_pos (ALL_ZERO_BAD)
