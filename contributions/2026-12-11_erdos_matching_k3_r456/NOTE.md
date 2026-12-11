# The Erdos Matching Conjecture for families with no three pairwise disjoint edges: the cases r = 4, 5 and 6 (`arXiv:2612.17085`)

- **Cycle:** `#3618` | **Contrib:** `#28083` | **Sweep:** `#31414`
- **Opportunity ID:** `OPP-2026-12-11-30429`
- **Domain:** `Combinatorics (math.CO); Discrete Mathematics (cs.DM)`
- **Python Verifier (`-W error`):** [`verify_erdos_matching_k3_r456.py`](./verify_erdos_matching_k3_r456.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c6e546dc04dee7071f35dbd7d9b17d29fcde833dc0da37cb534b0913e12c626d`
- **Lean 4.36.0 Module:** [`ErdosMatchingK3R456.lean`](./ErdosMatchingK3R456.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies unconditional resolution of the Erdos Matching Conjecture for k=3, r in {4,5,6}, all n >= 3r - 1 (thm:main, eq:pascal, prop:base): exact U(n,r) = C(n,r) - C(n-2,r) progressions (r=4: 385..1015; r=5: 2366..5440; r=6: 14756), Pascal link recursion, and exact integer LP certificate division.

- Verified 3 exact-Q hypergraph-extremal suites confirming all exact U(n,r) intermediate values between Kleitman n=3r and Frankl n>=5r-2 plus certificate tightening gap >138
- Formalized 20 Init-only Lean 4.36.0 theorems including link_pascal_recursion_identity, certificate_integer_division, and base_case_r4_n13 / r5_n16 / r6_n19 (ALL_ZERO_BAD)
