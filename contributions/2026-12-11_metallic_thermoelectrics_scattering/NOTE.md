# Metallic Thermoelectrics: Scattering back to the metal age (`arXiv:2612.17268`)

- **Cycle:** `#3511` | **Contrib:** `#27266` | **Sweep:** `#30417`
- **Opportunity ID:** `OPP-2026-12-11-30322`
- **Domain:** `Materials Science (cond-mat.mtrl-sci)`
- **Python Verifier (`-W error`):** [`verify_metallic_thermoelectrics_scattering.py`](./verify_metallic_thermoelectrics_scattering.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0a90f13ee8aeca8493095fdbc2b02c128e09b845aa470619655b88f10008b266`
- **Lean 4.36.0 Module:** [`MetallicThermoelectricsScattering.lean`](./MetallicThermoelectricsScattering.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies metallic Wiedemann-Franz figure-of-merit bound zT = (S^2 / L) / (1 + k_ph/k_e) <= S^2 / L (WF limit), Mott s-d two-band parallel conductivity & weighted Seebeck mixture, and Onsager power factor S^2 * sigma = L_1^2 / ((eT)^2 * L_0).

- Verified 3 exact-Q metallic-thermoelectric suites confirming WF zT limit, Mott s-d conductivity-weighted Seebeck balance, and power-factor transport integrals
- Formalized 20 Init-only Lean 4.36.0 theorems including two_band_seebeck_balance, electronic_limit_strict_when_phonon, and power_factor_cleared (ALL_ZERO_BAD)
