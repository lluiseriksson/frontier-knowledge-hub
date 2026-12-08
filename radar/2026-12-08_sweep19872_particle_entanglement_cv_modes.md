# Sweep #19872 — Witnessing particle entanglement through continuous-variable mode correlations (`arXiv:2612.11432`, Cycle #1865)

- **Date:** 2026-12-08
- **Paper:** *Witnessing particle entanglement through continuous-variable mode correlations*, `arXiv:2612.11432` (`Quantum Optics & CV Entanglement (quant-ph)`)
- **Contribution:** [#18376 — `contributions/2026-12-08_particle_entanglement_cv_modes/NOTE.md`](../contributions/2026-12-08_particle_entanglement_cv_modes/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19902` | **Verifier SHA-256:** `c48d056f9687d030c07d42516e494f7b74a00b8e3bdcadc1ea58fabb964d3988`
- **Verification:** **CLEAN PASS** — `python -W error verify_particle_entanglement_cv_modes.py` -> `CHECKS=36`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ParticleEntanglementCvModes.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q SU(2) Pythagorean half-angle boson expansions, N-boson beam-splitter binomial moments, and Duan separable lower bound >= 2 vs EPR squeezed violations
- Formalized 20 Init-only Lean 4.36.0 theorems for Duan threshold bounds, two-boson quartic norm conservation, and variance AM-GM lower bounds (ALL_ZERO_BAD)
