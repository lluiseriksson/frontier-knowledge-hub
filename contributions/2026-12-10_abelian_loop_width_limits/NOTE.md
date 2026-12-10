# Algebraic states and width limits in abelian loop kinematics (`arXiv:2612.09445`)

- **Cycle:** `#2952` | **Contrib:** `#24097` | **Sweep:** `#26743`
- **Opportunity ID:** `OPP-2026-12-10-26648`
- **Domain:** `General Relativity & Quantum Cosmology (gr-qc)`
- **Python Verifier (`-W error`):** [`verify_abelian_loop_kinematics.py`](./verify_abelian_loop_kinematics.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e454e05a6dd8777880239844d8787810275b3ea972b2e54ffe86cac0390c6d2c`
- **Lean 4.36.0 Module:** [`AbelianLoopWidthLimits.lean`](./AbelianLoopWidthLimits.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Weyl symplectic 2-cocycle associativity and antisymmetry eq4 / eq5, UV inverse-width flux variance scaling Q_r(J) = (Lambda/r) L2(J) eq:uv / thm:uv, and Gaussian algebraic-state Robertson uncertainty bounds.

- Verified 3 exact-Q suites covering Weyl 2-cocycle associativity, inverse-radius UV variance scaling r * Q_r = const, and Heisenberg uncertainty positivity
- Formalized 20 Init-only Lean 4.36.0 theorems including weyl_cocycle_identity, symplectic_antisym, and robertson_determinant_min (ALL_ZERO_BAD)
