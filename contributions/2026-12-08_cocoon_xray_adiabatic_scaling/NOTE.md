# A fast X-ray transient consistent with the cocoon emission from a neutron star merger (`arXiv:2612.11510`)

- **Cycle:** `#2109` | **Contrib:** `#18775` | **Sweep:** `#20561`
- **Opportunity ID:** `OPP-2026-12-08-20591`
- **Domain:** `Neutron-Star Merger Cocoon Astrophysics & Scaling Laws (astro-ph.HE)`
- **Python Verifier (`-W error`):** [`verify_cocoon_xray_adiabatic_scaling.py`](./verify_cocoon_xray_adiabatic_scaling.py) — `CHECKS=7`, `OVERALL: ALL PASS`, `CERT_SHA256=ceaf31e86a2beeb354038c8bf621b07c4725851faa8a18ac798a270ef83acc70`
- **Lean 4.36.0 Module:** [`lean/CocoonXrayAdiabaticScaling.lean`](./lean/CocoonXrayAdiabaticScaling.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies cleared-exponent cubic adiabatic cocoon energy scaling (Gamma_c E'_bo)^3 * V_ratio and structured jet off-axis ordering.

- Verified 7 exact-Q cleared-power cocoon thermal energy, peak luminosity, T^4 scaling, and jet off-axis exponent profiles
- Formalized 20 Init-only Lean 4.36.0 theorems including eIso3_exact_cube, lumFlux4_mono_g, and jetArg_mono (ALL_ZERO_BAD)
