# The Structure of Low Degree Boolean Functions on Grassmann Graphs (`arXiv:2612.11396`)

- **Cycle:** `#1835` | **Contrib:** `#18346` | **Sweep:** `#19842`
- **Opportunity ID:** `OPP-2026-12-08-19872`
- **Domain:** `Combinatorics & Boolean Analysis (math.CO)`
- **Python Verifier (`-W error`):** [`verify_low_degree_boolean_grassmann_graphs.py`](./verify_low_degree_boolean_grassmann_graphs.py) — `CHECKS=65`, `OVERALL: ALL PASS`, `CERT_SHA256=b9d4ef98c97c4f5f78fdbb518536e91513b1e4c361b47795a019bf26eb741ca8`
- **Lean 4.36.0 Module:** [`lean/LowDegreeBooleanGrassmannGraphs.lean`](./lean/LowDegreeBooleanGrassmannGraphs.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Classifies low-degree Boolean functions on Grassmann schemes J_q(n,k) via Gaussian binomial KMW gcd divisibility, Metsch thresholds, and canonical dictator subspaces.

- Verified exact Gaussian binomial q-Pascal identities for q=2,3, KMW divisibility gcd([n;k]_q,...,[n-d;k-d]_q) | E[f][n;k]_q, and Metsch thresholds on J_q(4,2)
- Formalized 20 Init-only Lean 4.36.0 theorems for q-binomial numerator/denominator positivity, Metsch denominator monotonicity, and Gaussian counts (ALL_ZERO_BAD)
