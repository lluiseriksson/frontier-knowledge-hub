# Tokens in the Bank: Cumulative Deadlines and Slack Reserves for Chunked-Prefill LLM Serving (`arXiv:2612.10091`)

- **Cycle:** `#2702` | **Contrib:** `#22307` | **Sweep:** `#24713`
- **Opportunity ID:** `OPP-2026-12-09-24618`
- **Domain:** `Computation and Language, LLM Chunked-Prefill Scheduling (cs.CL)`
- **Python Verifier (`-W error`):** [`verify_cumulative_deadline_token_bank.py`](./verify_cumulative_deadline_token_bank.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=37ffdf1e26b3c71a26a6a5cd59aea3ca1e335d5d35774b95077726f22be68f11`
- **Lean 4.36.0 Module:** [`lean/CumulativeDeadlineTokenBank.lean`](./lean/CumulativeDeadlineTokenBank.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies prefix-mean deadline equivalence, cumulative budget lower bound d_i >= l_i + D, and bounded banking slack <= J - D.

- Verified 3 exact-Q cumulative deadline schedules checking prop:prefix, prop:bank lower bound, and prop:bounded upper bound <= J - D
- Formalized 20 Init-only Lean 4.36.0 theorems including prefix_mean_equiv_deadline, prop_bank_lower_bound, and prop_bounded_banking_upper (ALL_ZERO_BAD)
