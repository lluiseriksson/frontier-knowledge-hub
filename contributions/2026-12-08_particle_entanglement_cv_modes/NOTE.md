# Witnessing particle entanglement through continuous-variable mode correlations (`arXiv:2612.11432`)

- **Cycle:** `#1865` | **Contrib:** `#18376` | **Sweep:** `#19872`
- **Opportunity ID:** `OPP-2026-12-08-19902`
- **Domain:** `Quantum Optics & CV Entanglement (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_particle_entanglement_cv_modes.py`](./verify_particle_entanglement_cv_modes.py) — `CHECKS=36`, `OVERALL: ALL PASS`, `CERT_SHA256=c48d056f9687d030c07d42516e494f7b74a00b8e3bdcadc1ea58fabb964d3988`
- **Lean 4.36.0 Module:** [`lean/ParticleEntanglementCvModes.lean`](./lean/ParticleEntanglementCvModes.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Duan CV separability witness W_C >= 2, two-boson SU(2) binomial Fock probabilities, and squeezed two-mode EPR violations 2 e^{-2r} < 2.

- Verified exact Q SU(2) Pythagorean half-angle boson expansions, N-boson beam-splitter binomial moments, and Duan separable lower bound >= 2 vs EPR squeezed violations
- Formalized 20 Init-only Lean 4.36.0 theorems for Duan threshold bounds, two-boson quartic norm conservation, and variance AM-GM lower bounds (ALL_ZERO_BAD)
