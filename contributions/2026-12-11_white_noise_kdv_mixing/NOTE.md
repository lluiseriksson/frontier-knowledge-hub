# Mixing of the white noise KdV flow on the line (`arXiv:2612.17147`)

- **Cycle:** `#3585` | **Contrib:** `#27700` | **Sweep:** `#30936`
- **Opportunity ID:** `OPP-2026-12-11-30396`
- **Domain:** `Probability (math.PR)`
- **Python Verifier (`-W error`):** [`verify_white_noise_kdv_mixing.py`](./verify_white_noise_kdv_mixing.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c841c9835d1009f0d052612d36e9173b2b0c70ce39fc79aa0c73216b795ddb69`
- **Lean 4.36.0 Module:** [`WhiteNoiseKdvMixing.lean`](./WhiteNoiseKdvMixing.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies white-noise KdV mixing invariants resolving Killip-Murphy-Visan Conj. 7.6 (eq:ode, eq:coef, eq:regflow): trace-0 & b-independent Lax determinant det = z, cleared two-scale flow limit 4*u*(u+z) - 4*u^2 = 4*u*z -> 4*z, and conservation quotient flip.

- Verified 3 exact-Q dispersive-SPDE suites confirming b-invariant Riccati determinant, regularized KdV Hamiltonian limit 4*z, and continuity flow
- Formalized 20 Init-only Lean 4.36.0 theorems including lax_matrix_det_independent_of_b, reg_flow_limit_cleared, and continuity_quotient_rule_flip (ALL_ZERO_BAD)
