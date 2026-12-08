# Sweep #19988 — Entangling two qubits with unequal couplings to a common cavity (`arXiv:2612.11491`, Cycle #1981)

- **Date:** 2026-12-08
- **Paper:** *Entangling two qubits with unequal couplings to a common cavity*, `arXiv:2612.11491` (`Cavity QED & Dispersive Entanglement (quant-ph)`)
- **Contribution:** [#18492 — `contributions/2026-12-08_schrieffer_wolff_unequal_cavity/NOTE.md`](../contributions/2026-12-08_schrieffer_wolff_unequal_cavity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20018` | **Verifier SHA-256:** `6db3e154d6c542bf87ab45ead2cfb9cbf2a276c601e03511ce9fa119e243ee5b`
- **Verification:** **CLEAN PASS** — `python -W error verify_schrieffer_wolff_unequal_cavity.py` -> `CHECKS=16`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SchriefferWolffUnequalCavity.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 16 exact-Q dispersive cavity-qubit operator commutators, flip-flop exchange strengths, and unitary propagator checks
- Formalized 20 Init-only Lean 4.36.0 theorems for SW second-order cancellation, Lie bracket antisymmetry, and dispersive coupling trace bounds (ALL_ZERO_BAD)
