# A proof of Kendall's Markov group conjecture (`arXiv:2612.11188`)

- **Cycle:** `#1891` | **Contrib:** `#18402` | **Sweep:** `#19898`
- **Opportunity ID:** `OPP-2026-12-08-19928`
- **Domain:** `Markov Semigroups & Probability Theory (math.PR)`
- **Python Verifier (`-W error`):** [`verify_kendall_markov_group_conjecture.py`](./verify_kendall_markov_group_conjecture.py) — `CHECKS=69`, `OVERALL: ALL PASS`, `CERT_SHA256=fd11101437782f1932882232396bb4413a9c0316326ff69f1f20cec44dfba163`
- **Lean 4.36.0 Module:** [`lean/KendallMarkovGroupConjecture.lean`](./lean/KendallMarkovGroupConjecture.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves Kendall's Markov group conjecture on l^1(S): m(T(t_0)) > 0 implies bounded generator A, bounded inverse T(t)^{-1} = e^{-tA}, and quantitative rates sup q_j <= ||T(t)^{-1}||^2/(4t).

- Verified exact Q Taylor-series exp(tQ) inverses and l^1 operator norm identity ||Q||_1 = 2 sup q_j, confirming t||A|| <= (1/2)||T(t)^{-1}||^2 and exit rate caps
- Formalized 20 Init-only Lean 4.36.0 theorems for the exact factor-2 equivalence between ||A|| and sup q_j bounds, overlap weights 2 D^2 eps, and TV bounds (ALL_ZERO_BAD)
