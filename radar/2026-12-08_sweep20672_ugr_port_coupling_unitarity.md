# Sweep #20672 — Topologically robust unidirectionally guided resonance (`arXiv:2612.11232`, Cycle #2220)

- **Date:** 2026-12-08
- **Paper:** *Topologically robust unidirectionally guided resonance*, `arXiv:2612.11232` (`Unidirectional Guided Resonance Optics & Coupled-Mode Unitarity (physics.optics)`)
- **Contribution:** [#18886 — `contributions/2026-12-08_ugr_port_coupling_unitarity/NOTE.md`](../contributions/2026-12-08_ugr_port_coupling_unitarity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20702` | **Verifier SHA-256:** `5d46586f2e235409a4e086d67d75d860b03c77abe85c2d3399b52576508b5035`
- **Verification:** **CLEAN PASS** — `python -W error verify_ugr_port_coupling_unitarity.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true UgrPortCouplingUnitarity.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q lossless slab scattering points confirming angle/phase-independent total decay rate 2*gamma
- Formalized 20 Init-only Lean 4.36.0 theorems including ports_sum_conserved, unitFactor_unitary, and duRaw_ugr_exact (ALL_ZERO_BAD)
