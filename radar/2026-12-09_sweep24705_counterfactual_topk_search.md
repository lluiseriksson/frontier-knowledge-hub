# Sweep #24705 — Branch Where It Matters: Counterfactual Value-Guided Search for Language Model Reasoning (`arXiv:2612.10107`, Cycle #2694)

- **Date:** 2026-12-09
- **Paper:** *Branch Where It Matters: Counterfactual Value-Guided Search for Language Model Reasoning*, `arXiv:2612.10107` (`Computation and Language, Counterfactual Value-Guided LLM Search (cs.CL)`)
- **Contribution:** [#22299 — `contributions/2026-12-09_counterfactual_topk_search/NOTE.md`](../contributions/2026-12-09_counterfactual_topk_search/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24610` | **Verifier SHA-256:** `922f3b6cdf4e9599f4d9a1abbbef6673ed3ed7c4bfce6a391106245094f930f4`
- **Verification:** **CLEAN PASS** — `python -W error verify_counterfactual_topk_search.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CounterfactualTopKSearch.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q counterfactual branching suites across exhaustive C(T,K) subset search and proven simple-regret upper bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including topk_swap_regret_bound, topk_pair_regret_sum, and gain_antitone_in_base (ALL_ZERO_BAD)
