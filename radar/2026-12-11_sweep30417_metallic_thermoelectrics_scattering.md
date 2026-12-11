# Sweep #30417 — Metallic Thermoelectrics: Scattering back to the metal age (`arXiv:2612.17268`, Cycle #3511)

- **Date:** 2026-12-11
- **Paper:** *Metallic Thermoelectrics: Scattering back to the metal age*, `arXiv:2612.17268` (`Materials Science (cond-mat.mtrl-sci)`)
- **Contribution:** [#27266 — `contributions/2026-12-11_metallic_thermoelectrics_scattering/NOTE.md`](../contributions/2026-12-11_metallic_thermoelectrics_scattering/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30322` | **Verifier SHA-256:** `0a90f13ee8aeca8493095fdbc2b02c128e09b845aa470619655b88f10008b266`
- **Verification:** **CLEAN PASS** — `python -W error verify_metallic_thermoelectrics_scattering.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MetallicThermoelectricsScattering.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q metallic-thermoelectric suites confirming WF zT limit, Mott s-d conductivity-weighted Seebeck balance, and power-factor transport integrals
- Formalized 20 Init-only Lean 4.36.0 theorems including two_band_seebeck_balance, electronic_limit_strict_when_phonon, and power_factor_cleared (ALL_ZERO_BAD)
