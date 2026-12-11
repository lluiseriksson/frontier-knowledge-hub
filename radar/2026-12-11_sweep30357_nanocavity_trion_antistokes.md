# Sweep #30357 — Nanocavity-enabled anti-Stokes initialisation of trions in quantum dots (`arXiv:2612.17341`, Cycle #3451)

- **Date:** 2026-12-11
- **Paper:** *Nanocavity-enabled anti-Stokes initialisation of trions in quantum dots*, `arXiv:2612.17341` (`Mesoscale and Nanoscale Physics (cond-mat.mes-hall); Materials Science (cond-mat.mtrl-sci); Optics (physics.optics); Quantum Physics (quant-ph)`)
- **Contribution:** [#27206 — `contributions/2026-12-11_nanocavity_trion_antistokes/NOTE.md`](../contributions/2026-12-11_nanocavity_trion_antistokes/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30262` | **Verifier SHA-256:** `773dd4d3797b39428ddc4abe55d58d43e44088f70c14f52aa5242cad9d2e6e65`
- **Verification:** **CLEAN PASS** — `python -W error verify_nanocavity_trion_antistokes.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NanocavityTrionAntistokes.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q plasmonic-QD suites confirming 360/400 meV anti-Stokes energy deficits, linear vs quadratic power scaling ratios, and bright/dim access gating
- Formalized 20 Init-only Lean 4.36.0 theorems including antistokes_energy_deficit_identity, quadratic_vs_linear_doubling_gap, and access_gating_intensity_gap (ALL_ZERO_BAD)
