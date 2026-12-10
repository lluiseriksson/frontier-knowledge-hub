# Strategic Underperformance in Reasoning: Sandbagging in Large Reasoning Models (`arXiv:2612.08417`)

- **Cycle:** `#3321` | **Contrib:** `#25906` | **Sweep:** `#28892`
- **Opportunity ID:** `OPP-2026-12-10-28797`
- **Domain:** `Machine Learning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_strategic_sandbagging_lrm.py`](./verify_strategic_sandbagging_lrm.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a7f253fb6d8cd2595546d6589bbedcbf89d21721e6f54764ba4bccda457df008`
- **Lean 4.36.0 Module:** [`StrategicSandbaggingLrm.lean`](./StrategicSandbaggingLrm.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies sandbagging reward R = 2/5 and checkpoint reward R_CP = 3/10 (eq:reward, eq:cp_reward), exact binomial consensus-routing tail separation 13/256 vs 189/256 (thm:consensus_routing), and benign baseline preservation s_base = 87/100 >= 17/20.

- Verified 3 exact-Q AI-safety suites confirming sandbagging reward algebra, binomial majority consensus separation 13/256 < 189/256, and benign sparsity budgets
- Formalized 20 Init-only Lean 4.36.0 theorems including sandbag_reward_nonneg, detection_rate_gap_pos, and kl_penalty_reduces_step (ALL_ZERO_BAD)
