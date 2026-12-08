# Physics-guided mechanistic weight editing: Resolving dynamical mismatches in AI weather models with LLMs (`arXiv:2612.11187`)

- **Cycle:** `#2246` | **Contrib:** `#19182` | **Sweep:** `#21143`
- **Opportunity ID:** `OPP-2026-12-08-21173`
- **Domain:** `AI Weather Mechanistic Editing & ERA5 Statistics (cs.LG, physics.ao-ph)`
- **Python Verifier (`-W error`):** [`verify_weather_model_variance_inflation.py`](./verify_weather_model_variance_inflation.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=10ab74a5e81b717d900d243233aaaa3819e89f6445f51ae921c7e98c065d05b6`
- **Lean 4.36.0 Module:** [`lean/WeatherModelVarianceInflation.lean`](./lean/WeatherModelVarianceInflation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies ERA5 studentized prediction variance inflation v >= 1 + 1/n_eff, reflection symmetry y0 <-> 2*ybar - y0, and mean optimality.

- Verified 3 exact-Q ERA5 out-of-sample anomaly prediction checks confirming baseline variance floor and non-negative studentized z^2
- Formalized 20 Init-only Lean 4.36.0 theorems including varInflNum_ge_base, varInflNum_reflect, and varInflNum_pos (ALL_ZERO_BAD)
