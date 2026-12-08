# A Schubert Sandwich: #P-Hardness and Conditional Completeness (`arXiv:2612.11453`)

- **Cycle:** `#1811` | **Contrib:** `#18322` | **Sweep:** `#19818`
- **Opportunity ID:** `OPP-2026-12-08-19848`
- **Domain:** `Algebraic Combinatorics & Counting Complexity (math.CO, cs.CC)`
- **Python Verifier (`-W error`):** [`verify_schubert_sandwich_sharp_p_hardness.py`](./verify_schubert_sandwich_sharp_p_hardness.py) — `CHECKS=9`, `OVERALL: ALL PASS`, `CERT_SHA256=c75fba703ccdb005ca55d554596e7a8a6a39210f11b2e79719f18312dc77ad6e`
- **Lean 4.36.0 Module:** [`lean/SchubertSandwichSharpPHardness.lean`](./lean/SchubertSandwichSharpPHardness.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Establishes #P-hardness and Parity-P completeness of Schubert counting via bounded-indegree bipartite orientations, capacity-2 allocations, and disjoint spaced-cut factorizations sigma_v = prod sigma_{v_p}.

- Verified exact Coxeter spaced-cut permutation commutation and Lehmer length additivity ell(v) = S * r alongside bipartite orientation counts matching #SAT mod 2^s
- Formalized 20 Init-only Lean 4.36.0 theorems for spaced-cut index separation k_{p+1} - k_p >= r + 1, block length additivity, and degree cap d <= 4 (ALL_ZERO_BAD)
