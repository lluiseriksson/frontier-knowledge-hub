# Sharp Liouville Dichotomy and Rigidity at the Sobolev Critical Threshold (`arXiv:2612.10688`)

- **Cycle:** `#2475` | **Contrib:** `#20980` | **Sweep:** `#23151`
- **Opportunity ID:** `OPP-2026-12-09-22677`
- **Domain:** `Semilinear Elliptic PDEs & Sobolev Critical Threshold Rigidity (math.AP)`
- **Python Verifier (`-W error`):** [`verify_sobolev_critical_liouville.py`](./verify_sobolev_critical_liouville.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=de6ac0c161a2bd4c64ea74b96b3b322525ac54f7dd164636cfbc0e96fbcde906`
- **Lean 4.36.0 Module:** [`lean/SobolevCriticalLiouville.lean`](./lean/SobolevCriticalLiouville.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Sobolev critical exponent identities p_S = (N+2)/(N-2) = 2^* - 1, scaling invariant kappa = N/(N-2), and Serrin curvature positivity.

- Verified 3 exact-Q Sobolev critical exponent, Aubin-Talenti bubble Laplacian, and Serrin constant c_N > 0 checks for N >= 3
- Formalized 20 Init-only Lean 4.36.0 theorems including sob_two_star_sub_den, sob_two_star_gt_two, and serrin_const_nonneg (ALL_ZERO_BAD)
