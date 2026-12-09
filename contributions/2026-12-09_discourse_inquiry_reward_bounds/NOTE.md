# Strategy of Inquiry: Operationalizing Discourse Theory for Learning to Ask (`arXiv:2612.10285`)

- **Cycle:** `#2627` | **Contrib:** `#21862` | **Sweep:** `#24193`
- **Opportunity ID:** `OPP-2026-12-09-24098`
- **Domain:** `Computation and Language, Discourse Inquiry RL (cs.CL)`
- **Python Verifier (`-W error`):** [`verify_discourse_inquiry_reward_bounds.py`](./verify_discourse_inquiry_reward_bounds.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=09de610439f476a43bcdd2fc359011e75b941c370c6f5a27982c76637aa7f87a`
- **Lean 4.36.0 Module:** [`lean/DiscourseInquiryRewardBounds.lean`](./lean/DiscourseInquiryRewardBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies inquiry sufficiency reward envelope -mu <= R(tau) <= 1, validity & turn monotonicity, and GRPO masked advantage normalization.

- Verified 3 exact-Q inquiry reward envelope, GRPO token-masked advantage average (11/120), and turn monotonicity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including reward_upper_bound_suf1, reward_lower_bound_suf0, and reward_monotone_in_validity (ALL_ZERO_BAD)
