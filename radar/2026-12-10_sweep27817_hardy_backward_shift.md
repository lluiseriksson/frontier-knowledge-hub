# Sweep #27817 — Extremal Properties of the Backward Shift Operator on Hardy Spaces (`arXiv:2612.08959`, Cycle #3136)

- **Date:** 2026-12-10
- **Paper:** *Extremal Properties of the Backward Shift Operator on Hardy Spaces*, `arXiv:2612.08959` (`Complex Variables / Analysis / Functional Analysis (math.CV; math.CA; math.FA)`)
- **Contribution:** [#25026 — `contributions/2026-12-10_hardy_backward_shift/NOTE.md`](../contributions/2026-12-10_hardy_backward_shift/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27722` | **Verifier SHA-256:** `acdf125c9fc63ab71c0a19d60374ebeace276177608f7163dd2466fb1bbabe54`
- **Verification:** **CLEAN PASS** — `python -W error verify_hardy_backward_shift.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HardyBackwardShift.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Hardy-space suites confirming Parseval shift contraction, concave obstacle coincidence vs harmonic strict-gap regions, and Holder conjugate exponent identities
- Formalized 20 Init-only Lean 4.36.0 theorems including holder_conjugate_cleared, discrete_harmonic_above_obstacle, and outer_factor_modulus_sq (ALL_ZERO_BAD)
