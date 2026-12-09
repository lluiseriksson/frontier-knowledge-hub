# Three-loop planar Feynman integrals for ee -> mumu and e mu -> e mu with one massive internal line (`arXiv:2612.10492`)

- **Cycle:** `#2555` | **Contrib:** `#21445` | **Sweep:** `#23676`
- **Opportunity ID:** `OPP-2026-12-09-23581`
- **Domain:** `Multi-Loop Feynman Integrals, Mandelstam Kinematics & Kibble Boundaries (hep-ph)`
- **Python Verifier (`-W error`):** [`verify_three_loop_mandelstam_kibble.py`](./verify_three_loop_mandelstam_kibble.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=1c7cb773859b9a3e1e957ec33f95189118cf97a7b1eca9f4c9aa6bac8a7b9ad1`
- **Lean 4.36.0 Module:** [`lean/ThreeLoopMandelstamKibble.lean`](./lean/ThreeLoopMandelstamKibble.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Mandelstam conservation s+t+u = 2m^2, Kibble physical boundary s*(t*u - m^4) > 0, t-channel domain bounds, and charge degree-8 partitions.

- Verified 3 exact-Q s-channel Kibble boundary, t-channel kinematic strip, and charge degree-8 partition checks
- Formalized 20 Init-only Lean 4.36.0 theorems including kibble_poly_pos, neg_t_neg_u_prod_nonneg, and threshold_excess_pos (ALL_ZERO_BAD)
