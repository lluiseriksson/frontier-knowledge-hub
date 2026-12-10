# Sweep #27269 — On the Exponential Decay to an Equilibrium for Non-Newtonian Compressible Fluids (`arXiv:2612.09255`, Cycle #3033)

- **Date:** 2026-12-10
- **Paper:** *On the Exponential Decay to an Equilibrium for Non-Newtonian Compressible Fluids*, `arXiv:2612.09255` (`Analysis of PDEs (math.AP)`)
- **Contribution:** [#24548 — `contributions/2026-12-10_nonnewtonian_fluid_decay/NOTE.md`](../contributions/2026-12-10_nonnewtonian_fluid_decay/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27174` | **Verifier SHA-256:** `20e57e7907cda943162609fa1ceba14cec9d17008c5a720d0fad6d59c7227014`
- **Verification:** **CLEAN PASS** — `python -W error verify_nonnewtonian_decay.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NonNewtonianFluidDecay.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering discrete mass flux conservation, Carreau monotone power-law stress, and geometric Lyapunov contraction
- Formalized 20 Init-only Lean 4.36.0 theorems including carreau_quad_doubled_nonneg, cubic_monotone_doubled_nonneg, and periodic_mass_conserved (ALL_ZERO_BAD)
