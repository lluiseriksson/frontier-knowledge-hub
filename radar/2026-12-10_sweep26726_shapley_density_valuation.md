# Sweep #26726 — Shapley Density: A Population Approach to Data Valuation (`arXiv:2612.09480`, Cycle #2935)

- **Date:** 2026-12-10
- **Paper:** *Shapley Density: A Population Approach to Data Valuation*, `arXiv:2612.09480` (`Statistical ML & Cooperative Game Theory (stat.ML; cs.GT)`)
- **Contribution:** [#24080 — `contributions/2026-12-10_shapley_density_valuation/NOTE.md`](../contributions/2026-12-10_shapley_density_valuation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26631` | **Verifier SHA-256:** `ad4916bcb072d43893f0a979f775c2d1d7a1bd02a77f88f0a34830fd4aaaf544`
- **Verification:** **CLEAN PASS** — `python -W error verify_shapley_density.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ShapleyDensityValuation.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering resolvent geometric Taylor remainders, 24-permutation Shapley efficiency, and ridge strong-convexity bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including log_subst_quotient_num, shapley_two_player_efficiency, and strong_convexity_1d_cleared (ALL_ZERO_BAD)
