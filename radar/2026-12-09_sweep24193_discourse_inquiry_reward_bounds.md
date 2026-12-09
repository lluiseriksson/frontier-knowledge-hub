# Sweep #24193 — Strategy of Inquiry: Operationalizing Discourse Theory for Learning to Ask (`arXiv:2612.10285`, Cycle #2627)

- **Date:** 2026-12-09
- **Paper:** *Strategy of Inquiry: Operationalizing Discourse Theory for Learning to Ask*, `arXiv:2612.10285` (`Computation and Language, Discourse Inquiry RL (cs.CL)`)
- **Contribution:** [#21862 — `contributions/2026-12-09_discourse_inquiry_reward_bounds/NOTE.md`](../contributions/2026-12-09_discourse_inquiry_reward_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24098` | **Verifier SHA-256:** `09de610439f476a43bcdd2fc359011e75b941c370c6f5a27982c76637aa7f87a`
- **Verification:** **CLEAN PASS** — `python -W error verify_discourse_inquiry_reward_bounds.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DiscourseInquiryRewardBounds.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q inquiry reward envelope, GRPO token-masked advantage average (11/120), and turn monotonicity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including reward_upper_bound_suf1, reward_lower_bound_suf0, and reward_monotone_in_validity (ALL_ZERO_BAD)
