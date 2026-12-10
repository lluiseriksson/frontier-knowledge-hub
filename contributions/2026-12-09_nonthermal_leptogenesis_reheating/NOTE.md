# Probing reheating temperature in non-thermal leptogenesis from inflaton decay (`arXiv:2612.10002`)

- **Cycle:** `#2733` | **Contrib:** `#22753` | **Sweep:** `#25189`
- **Opportunity ID:** `OPP-2026-12-09-25094`
- **Domain:** `High Energy Physics & Cosmology, Non-Thermal Leptogenesis Reheating (hep-ph, astro-ph.CO)`
- **Python Verifier (`-W error`):** [`verify_nonthermal_leptogenesis.py`](./verify_nonthermal_leptogenesis.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f9cf2e12bbba726cbf92250956b139e72b02c096a5d4469888b0a05ce797a598`
- **Lean 4.36.0 Module:** [`lean/NonThermalLeptogenesisReheating.lean`](./lean/NonThermalLeptogenesisReheating.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 2:1 inflaton-decay vs N-dominated baryon yield ratio, rational Davidson-Ibarra CP bound, and m_min^{-2} reheating scaling.

- Verified 3 exact-Q suites covering sphaleron baryon yields, rational pi-bracketed Davidson-Ibarra bounds, and 3 non-thermal m_min regimes
- Formalized 20 Init-only Lean 4.36.0 theorems including decay_vs_ndom_ratio_matched, di_cp_abs_bound_sq, and asymmetry_antisymmetric_under_cp (ALL_ZERO_BAD)
