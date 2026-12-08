# Sweep #20561 — A fast X-ray transient consistent with the cocoon emission from a neutron star merger (`arXiv:2612.11510`, Cycle #2109)

- **Date:** 2026-12-08
- **Paper:** *A fast X-ray transient consistent with the cocoon emission from a neutron star merger*, `arXiv:2612.11510` (`Neutron-Star Merger Cocoon Astrophysics & Scaling Laws (astro-ph.HE)`)
- **Contribution:** [#18775 — `contributions/2026-12-08_cocoon_xray_adiabatic_scaling/NOTE.md`](../contributions/2026-12-08_cocoon_xray_adiabatic_scaling/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20591` | **Verifier SHA-256:** `ceaf31e86a2beeb354038c8bf621b07c4725851faa8a18ac798a270ef83acc70`
- **Verification:** **CLEAN PASS** — `python -W error verify_cocoon_xray_adiabatic_scaling.py` -> `CHECKS=7`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CocoonXrayAdiabaticScaling.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 7 exact-Q cleared-power cocoon thermal energy, peak luminosity, T^4 scaling, and jet off-axis exponent profiles
- Formalized 20 Init-only Lean 4.36.0 theorems including eIso3_exact_cube, lumFlux4_mono_g, and jetArg_mono (ALL_ZERO_BAD)
