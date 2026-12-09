# Noise Forcing: Noise-Aware Teacher Supervision for Few-Step Visual Generation (`arXiv:2612.10879`)

- **Cycle:** `#2374` | **Contrib:** `#20110` | **Sweep:** `#22161`
- **Opportunity ID:** `OPP-2026-12-09-22191`
- **Domain:** `Flow-Matching Noise Forcing & Pinsker KL Error Bounds (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_noise_forcing_kl_contraction.py`](./verify_noise_forcing_kl_contraction.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5c89d8312db7769e1f81abe15a071c963694a1a6fd2e1bcb06ec64c11f4b5db5`
- **Lean 4.36.0 Module:** [`lean/NoiseForcingKlContraction.lean`](./lean/NoiseForcingKlContraction.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies rectified-flow shared-noising variance conservation (a*t)^2 + (s^2 - a^2 t^2) = s^2 and Pinsker teacher-supervision KL bound.

- Verified 3 exact-Q shared-noising variance conservation, Pinsker KL discrepancy enclosure, and score MSE nonnegativity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including totalNoiseVar_exact, marginGap_exact, and sharedRemVar_nonneg (ALL_ZERO_BAD)
