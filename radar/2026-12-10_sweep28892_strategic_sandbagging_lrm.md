# Sweep #28892 — Strategic Underperformance in Reasoning: Sandbagging in Large Reasoning Models (`arXiv:2612.08417`, Cycle #3321)

- **Date:** 2026-12-10
- **Paper:** *Strategic Underperformance in Reasoning: Sandbagging in Large Reasoning Models*, `arXiv:2612.08417` (`Machine Learning (cs.LG)`)
- **Contribution:** [#25906 — `contributions/2026-12-10_strategic_sandbagging_lrm/NOTE.md`](../contributions/2026-12-10_strategic_sandbagging_lrm/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28797` | **Verifier SHA-256:** `a7f253fb6d8cd2595546d6589bbedcbf89d21721e6f54764ba4bccda457df008`
- **Verification:** **CLEAN PASS** — `python -W error verify_strategic_sandbagging_lrm.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true StrategicSandbaggingLrm.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q AI-safety suites confirming sandbagging reward algebra, binomial majority consensus separation 13/256 < 189/256, and benign sparsity budgets
- Formalized 20 Init-only Lean 4.36.0 theorems including sandbag_reward_nonneg, detection_rate_gap_pos, and kl_penalty_reduces_step (ALL_ZERO_BAD)
