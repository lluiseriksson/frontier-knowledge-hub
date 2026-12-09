# Branch Where It Matters: Counterfactual Value-Guided Search for Language Model Reasoning (`arXiv:2612.10107`)

- **Cycle:** `#2694` | **Contrib:** `#22299` | **Sweep:** `#24705`
- **Opportunity ID:** `OPP-2026-12-09-24610`
- **Domain:** `Computation and Language, Counterfactual Value-Guided LLM Search (cs.CL)`
- **Python Verifier (`-W error`):** [`verify_counterfactual_topk_search.py`](./verify_counterfactual_topk_search.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=922f3b6cdf4e9599f4d9a1abbbef6673ed3ed7c4bfce6a391106245094f930f4`
- **Lean 4.36.0 Module:** [`lean/CounterfactualTopKSearch.lean`](./lean/CounterfactualTopKSearch.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies counterfactual gain G_t = max Q_inf - Q_inf(a_t^0), combinatorial Top-K optimality, and uniform simple-regret bound <= 2*K*r.

- Verified 3 exact-Q counterfactual branching suites across exhaustive C(T,K) subset search and proven simple-regret upper bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including topk_swap_regret_bound, topk_pair_regret_sum, and gain_antitone_in_base (ALL_ZERO_BAD)
