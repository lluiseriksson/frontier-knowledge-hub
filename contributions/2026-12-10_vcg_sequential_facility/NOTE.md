# An efficient delayed variable-and-constraint generation framework for the sequential competitive facility location problem (`arXiv:2612.08849`)

- **Cycle:** `#3182` | **Contrib:** `#25437` | **Sweep:** `#28308`
- **Opportunity ID:** `OPP-2026-12-10-28213`
- **Domain:** `Optimization and Control (math.OC)`
- **Python Verifier (`-W error`):** [`verify_vcg_sequential_facility.py`](./verify_vcg_sequential_facility.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=32643dd28541936823ecd0de256c4ec5b5b9a268c8203352fe782ceeb0dc49e4`
- **Lean 4.36.0 Module:** [`VcgSequentialFacility.lean`](./VcgSequentialFacility.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact 2r competitive capture instance and 2r/11 + 5/154 mismatch surplus section_appendix, master-subproblem bounds Q(x) <= z <= theta_hat thm:ub/thm:lb, and zero-sum leader-follower duality eq:leader_follower.

- Verified 3 exact-Q Stackelberg facility suites confirming 2r/11 + 5/154 exact gap, minimax relaxation bracketing, and leader-follower complementarity
- Formalized 20 Init-only Lean 4.36.0 theorems including five_over_154_cleared, master_subproblem_sandwich, and symmetric_r_budget_sum (ALL_ZERO_BAD)
