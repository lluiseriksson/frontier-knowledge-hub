# Tailoring Ultrafast Optothermal and Surface Plasmon Polariton Regimes in Nickel via Double-Pulse Femtosecond Excitation and Neural Surrogate Modelling (`arXiv:2612.17102`)

- **Cycle:** `#3610` | **Contrib:** `#27725` | **Sweep:** `#30961`
- **Opportunity ID:** `OPP-2026-12-11-30421`
- **Domain:** `Optics (physics.optics); Materials Science (cond-mat.mtrl-sci); Computational Physics (physics.comp-ph)`
- **Python Verifier (`-W error`):** [`verify_nickel_double_pulse_spp.py`](./verify_nickel_double_pulse_spp.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f42c1d377e5c14637d602ad0d1f15bf8aa6e96d97fe0c278f9dc279c77a89dfe`
- **Lean 4.36.0 Module:** [`NickelDoublePulseSpp.lean`](./NickelDoublePulseSpp.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies double-pulse femtosecond laser optothermal/SPP response bounds on Ni across lambda_L in [248, 1030] nm & delay [0, 10] ps: 8-output surrogate parameter regimes (5 regimes), melting threshold [3/50, 4/25] J/cm^2, 1-2 ps e-ph thermalization, and convex SPP normalized index brackets.

- Verified 3 exact-Q ultrafast-plasmonics suites confirming fluence window bounds, 8-to-5 surrogate/regime dimensionality, and convex SPP multi-objective scoring
- Formalized 20 Init-only Lean 4.36.0 theorems including normalized_index_bracket, normalized_index_upper, and wavelength_band_span (ALL_ZERO_BAD)
