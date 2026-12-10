# Period functions of quasilinear equations involving the p-Laplace operator (`arXiv:2612.08582`)

- **Cycle:** `#3264` | **Contrib:** `#25519` | **Sweep:** `#28390`
- **Opportunity ID:** `OPP-2026-12-10-28295`
- **Domain:** `Dynamical Systems (math.DS)`
- **Python Verifier (`-W error`):** [`verify_plaplace_period_monotone.py`](./verify_plaplace_period_monotone.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ac1a81a3a1a5568d12901037995f8bea681f5fc0c3c0941066d355f1e10aa59c`
- **Lean 4.36.0 Module:** [`PlaplacePeriodMonotone.lean`](./PlaplacePeriodMonotone.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact rationalized p-Laplace Hamiltonian for p=3/2, q=3 (-1/3 < -7/192 < 0) (eq:ode1), involution projection idempotence P_sigma^2 = P_sigma and self-adjoint pairing = 12 (prop:pairing), and paired derivative exponent ordering 1 < p < 2 < q (thm:main).

- Verified 3 exact-Q p-Laplace period-function suites confirming rationalized center/orbit Hamiltonians, involution projection self-adjoint pairing 12, and exponent ordering
- Formalized 20 Init-only Lean 4.36.0 theorems including pairing_self_adjoint_two_point, involution_projection_antisym, and exponent_pq_ordering (ALL_ZERO_BAD)
