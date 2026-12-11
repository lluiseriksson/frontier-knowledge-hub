# Nanocavity-enabled anti-Stokes initialisation of trions in quantum dots (`arXiv:2612.17341`)

- **Cycle:** `#3451` | **Contrib:** `#27206` | **Sweep:** `#30357`
- **Opportunity ID:** `OPP-2026-12-11-30262`
- **Domain:** `Mesoscale and Nanoscale Physics (cond-mat.mes-hall); Materials Science (cond-mat.mtrl-sci); Optics (physics.optics); Quantum Physics (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_nanocavity_trion_antistokes.py`](./verify_nanocavity_trion_antistokes.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=773dd4d3797b39428ddc4abe55d58d43e44088f70c14f52aa5242cad9d2e6e65`
- **Lean 4.36.0 Module:** [`NanocavityTrionAntistokes.lean`](./NanocavityTrionAntistokes.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies sub-gap anti-Stokes detuning up to 400 meV & surface-state resonance at 360 meV (< 400 meV) above Stokes PL, linear pump-power 2x scaling vs 4x two-photon discrimination, and prompt decay rate / bright-dim probability gating.

- Verified 3 exact-Q plasmonic-QD suites confirming 360/400 meV anti-Stokes energy deficits, linear vs quadratic power scaling ratios, and bright/dim access gating
- Formalized 20 Init-only Lean 4.36.0 theorems including antistokes_energy_deficit_identity, quadratic_vs_linear_doubling_gap, and access_gating_intensity_gap (ALL_ZERO_BAD)
