# Sweep #24713 — Tokens in the Bank: Cumulative Deadlines and Slack Reserves for Chunked-Prefill LLM Serving (`arXiv:2612.10091`, Cycle #2702)

- **Date:** 2026-12-09
- **Paper:** *Tokens in the Bank: Cumulative Deadlines and Slack Reserves for Chunked-Prefill LLM Serving*, `arXiv:2612.10091` (`Computation and Language, LLM Chunked-Prefill Scheduling (cs.CL)`)
- **Contribution:** [#22307 — `contributions/2026-12-09_cumulative_deadline_token_bank/NOTE.md`](../contributions/2026-12-09_cumulative_deadline_token_bank/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24618` | **Verifier SHA-256:** `37ffdf1e26b3c71a26a6a5cd59aea3ca1e335d5d35774b95077726f22be68f11`
- **Verification:** **CLEAN PASS** — `python -W error verify_cumulative_deadline_token_bank.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CumulativeDeadlineTokenBank.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q cumulative deadline schedules checking prop:prefix, prop:bank lower bound, and prop:bounded upper bound <= J - D
- Formalized 20 Init-only Lean 4.36.0 theorems including prefix_mean_equiv_deadline, prop_bank_lower_bound, and prop_bounded_banking_upper (ALL_ZERO_BAD)
