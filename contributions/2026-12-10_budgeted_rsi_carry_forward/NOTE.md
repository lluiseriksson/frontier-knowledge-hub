# What Carries Forward After Failure? Budgeted Recursive Self-Improvement in Embodied Agents (`arXiv:2612.08379`)

- **Cycle:** `#3333` | **Contrib:** `#25918` | **Sweep:** `#28904`
- **Opportunity ID:** `OPP-2026-12-10-28809`
- **Domain:** `Machine Learning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_budgeted_rsi_carry_forward.py`](./verify_budgeted_rsi_carry_forward.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=3ab6d1225daf969c838500e46c308986667437c34e5ff6da5c3ac2882f5d5252`
- **Lean 4.36.0 Module:** [`BudgetedRsiCarryForward.lean`](./BudgetedRsiCarryForward.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies binary task completion gates Y_j = 3/5 (eq:task-score), signed prefix carry-forward trajectory [-1, -1, 0, 1, 1, 2] with recovery time T_rec = 3 and transfer gain 1/3 > 0 (eq:process-prefix, eq:process-event-times), and process ledger normalization.

- Verified 3 exact-Q recursive-improvement suites confirming compound binary gates, failure-recovery stopping time T_rec = 3, and normalized ledger weights
- Formalized 20 Init-only Lean 4.36.0 theorems including binary_diff_upper, binary_diff_lower, and reset_vs_keep_telescope (ALL_ZERO_BAD)
