# Sweep #30936 — Mixing of the white noise KdV flow on the line (`arXiv:2612.17147`, Cycle #3585)

- **Date:** 2026-12-11
- **Paper:** *Mixing of the white noise KdV flow on the line*, `arXiv:2612.17147` (`Probability (math.PR)`)
- **Contribution:** [#27700 — `contributions/2026-12-11_white_noise_kdv_mixing/NOTE.md`](../contributions/2026-12-11_white_noise_kdv_mixing/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30396` | **Verifier SHA-256:** `c841c9835d1009f0d052612d36e9173b2b0c70ce39fc79aa0c73216b795ddb69`
- **Verification:** **CLEAN PASS** — `python -W error verify_white_noise_kdv_mixing.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true WhiteNoiseKdvMixing.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q dispersive-SPDE suites confirming b-invariant Riccati determinant, regularized KdV Hamiltonian limit 4*z, and continuity flow
- Formalized 20 Init-only Lean 4.36.0 theorems including lax_matrix_det_independent_of_b, reg_flow_limit_cleared, and continuity_quotient_rule_flip (ALL_ZERO_BAD)
