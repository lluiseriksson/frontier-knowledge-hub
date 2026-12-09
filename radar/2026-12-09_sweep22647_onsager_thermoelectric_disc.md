# Sweep #22647 — Effective thermoelectric properties of a two-dimensional doubly periodic medium with restructuring (`arXiv:2612.10802`, Cycle #2415)

- **Date:** 2026-12-09
- **Paper:** *Effective thermoelectric properties of a two-dimensional doubly periodic medium with restructuring*, `arXiv:2612.10802` (`Effective Thermoelectric Onsager Media (cond-mat.mtrl-sci)`)
- **Contribution:** [#20541 — `contributions/2026-12-09_onsager_thermoelectric_disc/NOTE.md`](../contributions/2026-12-09_onsager_thermoelectric_disc/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22237` | **Verifier SHA-256:** `c71606e99ef4badd6abb527ddf5552fc8e6dffdea87424ead7f5e41e0c3d38f3`
- **Verification:** **CLEAN PASS** — `python -W error verify_onsager_thermoelectric_disc.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true OnsagerThermoelectricDisc.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Onsager entropy-production PSD, restructuring conductivity drop Delta in [0, 1), and two-disk area fraction checks
- Formalized 20 Init-only Lean 4.36.0 theorems including symmFlux_eq_onsagerQuad, onsagerDet_nonneg_of_psd, and onsagerQuad_scale_fields (ALL_ZERO_BAD)
