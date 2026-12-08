# Sweep #19831 — Unfitted Space-Time Methods for the First-Order Wave System on Moving Domains (`arXiv:2612.11422`, Cycle #1824)

- **Date:** 2026-12-08
- **Paper:** *Unfitted Space-Time Methods for the First-Order Wave System on Moving Domains*, `arXiv:2612.11422` (`Numerical PDEs & Space-Time FEM (math.NA)`)
- **Contribution:** [#18335 — `contributions/2026-12-08_unfitted_spacetime_wave_moving/NOTE.md`](../contributions/2026-12-08_unfitted_spacetime_wave_moving/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19861` | **Verifier SHA-256:** `d2d6df294613c8c97e5ee351fa2b0eb337ec60aecf109cc973c4722288e119e0`
- **Verification:** **CLEAN PASS** — `python -W error verify_unfitted_spacetime_wave_moving.py` -> `CHECKS=19`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true UnfittedSpacetimeWaveMoving.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q polynomial integration-by-parts identities on [0,1], space-time slab endpoint trace bounds <= 8 dt^{-1}, time-derivative inverse estimates <= 12 dt^{-2}, and commutators
- Formalized 20 Init-only Lean 4.36.0 theorems for skew-symmetric flux cancellation, inverse trace vs time-derivative hierarchy (8 <= 12), and ghost-norm monotonicity (ALL_ZERO_BAD)
