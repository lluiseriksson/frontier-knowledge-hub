# When Majority Vote Hurts: LLM-Judge Panels Can Trail a Single Judge under Frozen Evaluation Protocols (`arXiv:2612.11523`)

- **Cycle:** `#2036` | **Contrib:** `#18547` | **Sweep:** `#20043`
- **Opportunity ID:** `OPP-2026-12-08-20073`
- **Domain:** `LLM Evaluation Theory & Social Choice (cs.MA)`
- **Python Verifier (`-W error`):** [`verify_majority_vote_correlated_bloc_trap.py`](./verify_majority_vote_correlated_bloc_trap.py) — `CHECKS=7`, `OVERALL: ALL PASS`, `CERT_SHA256=e2eda8f4270867e5f05bc421529e38ca730e94b9a3a2fb91978f600dea6f3266`
- **Lean 4.36.0 Module:** [`lean/MajorityVoteCorrelatedBlocTrap.lean`](./lean/MajorityVoteCorrelatedBlocTrap.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies correlated-bloc majority trap b > K/2 => a_maj = beta < a*, conditional precision (1-eA-eB+q)/(1-eA-eB+2q), and observable-marginal non-identifiability.

- Verified 7 exact-Q confusion-table precision formulas, correlated bloc traps, and identical-marginal balanced minimax-hard judge pairs
- Formalized 20 Init-only Lean 4.36.0 theorems including prec_den_sub_num, prec_num_le_den, and binary_error_decomp (ALL_ZERO_BAD)
