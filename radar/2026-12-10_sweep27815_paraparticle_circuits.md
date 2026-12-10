# Sweep #27815 — Beyond Ideal Paraparticles in Superconducting Circuits (`arXiv:2612.08966`, Cycle #3134)

- **Date:** 2026-12-10
- **Paper:** *Beyond Ideal Paraparticles in Superconducting Circuits*, `arXiv:2612.08966` (`Strongly Correlated Electrons / Quantum Physics (cond-mat.str-el; quant-ph)`)
- **Contribution:** [#25024 — `contributions/2026-12-10_paraparticle_circuits/NOTE.md`](../contributions/2026-12-10_paraparticle_circuits/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27720` | **Verifier SHA-256:** `409220c138ab8d8d1cf20287f3013d9f41975813b3cf7cc88a557bc4dc107228`
- **Verification:** **CLEAN PASS** — `python -W error verify_paraparticle_circuits.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ParaparticleCircuits.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q superconducting paraparticle suites confirming staggered conjugation polarity flip, traceless chi=0 spectral symmetry, and complete orthogonal flavor projectors
- Formalized 20 Init-only Lean 4.36.0 theorems including staggered_hopping_sign_flip, particle_hole_spectral_trace_zero, and projector_idempotent_scalar (ALL_ZERO_BAD)
