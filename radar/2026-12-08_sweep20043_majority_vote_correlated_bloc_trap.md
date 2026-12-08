# Sweep #20043 — When Majority Vote Hurts: LLM-Judge Panels Can Trail a Single Judge under Frozen Evaluation Protocols (`arXiv:2612.11523`, Cycle #2036)

- **Date:** 2026-12-08
- **Paper:** *When Majority Vote Hurts: LLM-Judge Panels Can Trail a Single Judge under Frozen Evaluation Protocols*, `arXiv:2612.11523` (`LLM Evaluation Theory & Social Choice (cs.MA)`)
- **Contribution:** [#18547 — `contributions/2026-12-08_majority_vote_correlated_bloc_trap/NOTE.md`](../contributions/2026-12-08_majority_vote_correlated_bloc_trap/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20073` | **Verifier SHA-256:** `e2eda8f4270867e5f05bc421529e38ca730e94b9a3a2fb91978f600dea6f3266`
- **Verification:** **CLEAN PASS** — `python -W error verify_majority_vote_correlated_bloc_trap.py` -> `CHECKS=7`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MajorityVoteCorrelatedBlocTrap.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 7 exact-Q confusion-table precision formulas, correlated bloc traps, and identical-marginal balanced minimax-hard judge pairs
- Formalized 20 Init-only Lean 4.36.0 theorems including prec_den_sub_num, prec_num_le_den, and binary_error_decomp (ALL_ZERO_BAD)
