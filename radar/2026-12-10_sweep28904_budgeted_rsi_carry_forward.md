# Sweep #28904 — What Carries Forward After Failure? Budgeted Recursive Self-Improvement in Embodied Agents (`arXiv:2612.08379`, Cycle #3333)

- **Date:** 2026-12-10
- **Paper:** *What Carries Forward After Failure? Budgeted Recursive Self-Improvement in Embodied Agents*, `arXiv:2612.08379` (`Machine Learning (cs.LG)`)
- **Contribution:** [#25918 — `contributions/2026-12-10_budgeted_rsi_carry_forward/NOTE.md`](../contributions/2026-12-10_budgeted_rsi_carry_forward/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28809` | **Verifier SHA-256:** `3ab6d1225daf969c838500e46c308986667437c34e5ff6da5c3ac2882f5d5252`
- **Verification:** **CLEAN PASS** — `python -W error verify_budgeted_rsi_carry_forward.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BudgetedRsiCarryForward.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q recursive-improvement suites confirming compound binary gates, failure-recovery stopping time T_rec = 3, and normalized ledger weights
- Formalized 20 Init-only Lean 4.36.0 theorems including binary_diff_upper, binary_diff_lower, and reset_vs_keep_telescope (ALL_ZERO_BAD)
