# The Price of Max--Min Fairness in Massive MIMO: An Exact Penalty Identity and a Universal Large-Array Constant (`arXiv:2612.08341`)

- **Cycle:** `#3344` | **Contrib:** `#25929` | **Sweep:** `#28915`
- **Opportunity ID:** `OPP-2026-12-10-28820`
- **Domain:** `Information Theory / Signal Processing (cs.IT; eess.SP)`
- **Python Verifier (`-W error`):** [`verify_massive_mimo_max_min_penalty.py`](./verify_massive_mimo_max_min_penalty.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=85aa3c50755f98a5f3fc237a655d6df780a66489e791cdd8502e6f6b5691fc07`
- **Lean 4.36.0 Module:** [`MassiveMimoMaxMinPenalty.lean`](./MassiveMimoMaxMinPenalty.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies all-active water-filling condition rho = 12 > 8 with feasible ZF budget 2/3 <= 1 (lem:active, eq:zfregion), exact AM/GM inverse-gain ratio 25/16 < 2 bounding fairness penalty < 1 bit (thm:identity), and Rayleigh ZF covariance 3/4, corr 1/8, E[d_i d_j] = 1/48 (lem:cov).

- Verified 3 exact-Q massive-MIMO info-theory suites confirming water-filling active condition, AM/GM penalty ratio 25/16, and exact Rayleigh covariance laws
- Formalized 20 Init-only Lean 4.36.0 theorems including am_gm_two_users_sq, zf_dof_excess_pos, and variance_denom_pos (ALL_ZERO_BAD)
