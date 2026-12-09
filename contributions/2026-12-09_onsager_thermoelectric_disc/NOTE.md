# Effective thermoelectric properties of a two-dimensional doubly periodic medium with restructuring (`arXiv:2612.10802`)

- **Cycle:** `#2415` | **Contrib:** `#20541` | **Sweep:** `#22647`
- **Opportunity ID:** `OPP-2026-12-09-22237`
- **Domain:** `Effective Thermoelectric Onsager Media (cond-mat.mtrl-sci)`
- **Python Verifier (`-W error`):** [`verify_onsager_thermoelectric_disc.py`](./verify_onsager_thermoelectric_disc.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c71606e99ef4badd6abb527ddf5552fc8e6dffdea87424ead7f5e41e0c3d38f3`
- **Lean 4.36.0 Module:** [`lean/OnsagerThermoelectricDisc.lean`](./lean/OnsagerThermoelectricDisc.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Onsager thermoelectric entropy-production PSD sigma*chi - gamma^2 >= 0, quadratic flux identity, and restructuring conductivity drop.

- Verified 3 exact-Q Onsager entropy-production PSD, restructuring conductivity drop Delta in [0, 1), and two-disk area fraction checks
- Formalized 20 Init-only Lean 4.36.0 theorems including symmFlux_eq_onsagerQuad, onsagerDet_nonneg_of_psd, and onsagerQuad_scale_fields (ALL_ZERO_BAD)
