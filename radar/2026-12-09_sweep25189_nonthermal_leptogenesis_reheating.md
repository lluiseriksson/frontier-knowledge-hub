# Sweep #25189 — Probing reheating temperature in non-thermal leptogenesis from inflaton decay (`arXiv:2612.10002`, Cycle #2733)

- **Date:** 2026-12-09
- **Paper:** *Probing reheating temperature in non-thermal leptogenesis from inflaton decay*, `arXiv:2612.10002` (`High Energy Physics & Cosmology, Non-Thermal Leptogenesis Reheating (hep-ph, astro-ph.CO)`)
- **Contribution:** [#22753 — `contributions/2026-12-09_nonthermal_leptogenesis_reheating/NOTE.md`](../contributions/2026-12-09_nonthermal_leptogenesis_reheating/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25094` | **Verifier SHA-256:** `f9cf2e12bbba726cbf92250956b139e72b02c096a5d4469888b0a05ce797a598`
- **Verification:** **CLEAN PASS** — `python -W error verify_nonthermal_leptogenesis.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NonThermalLeptogenesisReheating.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering sphaleron baryon yields, rational pi-bracketed Davidson-Ibarra bounds, and 3 non-thermal m_min regimes
- Formalized 20 Init-only Lean 4.36.0 theorems including decay_vs_ndom_ratio_matched, di_cp_abs_bound_sq, and asymmetry_antisymmetric_under_cp (ALL_ZERO_BAD)
