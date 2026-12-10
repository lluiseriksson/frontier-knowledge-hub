# Some problems on (0,1)-matrices with restricted permanental minors (`arXiv:2612.09549`)

- **Cycle:** `#2910` | **Contrib:** `#23675` | **Sweep:** `#26256`
- **Opportunity ID:** `OPP-2026-12-10-26161`
- **Domain:** `Combinatorial Matrix Theory (math.CO)`
- **Python Verifier (`-W error`):** [`verify_permanental_minors.py`](./verify_permanental_minors.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=92e64fdfe2a3f600494e1c0fc14e370db5a4743c5e5c5c1d57ab94ef11aef7cb`
- **Lean 4.36.0 Module:** [`PermanentalMinorsBinary.lean`](./PermanentalMinorsBinary.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Brualdi-Shader permanental contraction minors M(Z_5)={6,18} on J_4, cyclic doubly stochastic permanent ratios (I_m + P_m)/2, DAG path minor generation (2t+1)*2^{k-i}, and h(m) <= m^2.

- Verified 3 exact permanent-permutation suites covering 5x5 contracted J_4 minors {6, 18}, cyclic m=3..5 doubly stochastic equality, and exact DAG minor enumeration
- Formalized 20 Init-only Lean 4.36.0 theorems including hm_quadratic_lower_le_sq_cleared, dag_path_step_identity, and bapat_minor_ge_perm (ALL_ZERO_BAD)
