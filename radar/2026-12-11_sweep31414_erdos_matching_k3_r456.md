# Sweep #31414 — The Erdos Matching Conjecture for families with no three pairwise disjoint edges: the cases r = 4, 5 and 6 (`arXiv:2612.17085`, Cycle #3618)

- **Date:** 2026-12-11
- **Paper:** *The Erdos Matching Conjecture for families with no three pairwise disjoint edges: the cases r = 4, 5 and 6*, `arXiv:2612.17085` (`Combinatorics (math.CO); Discrete Mathematics (cs.DM)`)
- **Contribution:** [#28083 — `contributions/2026-12-11_erdos_matching_k3_r456/NOTE.md`](../contributions/2026-12-11_erdos_matching_k3_r456/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30429` | **Verifier SHA-256:** `c6e546dc04dee7071f35dbd7d9b17d29fcde833dc0da37cb534b0913e12c626d`
- **Verification:** **CLEAN PASS** — `python -W error verify_erdos_matching_k3_r456.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ErdosMatchingK3R456.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q hypergraph-extremal suites confirming all exact U(n,r) intermediate values between Kleitman n=3r and Frankl n>=5r-2 plus certificate tightening gap >138
- Formalized 20 Init-only Lean 4.36.0 theorems including link_pascal_recursion_identity, certificate_integer_division, and base_case_r4_n13 / r5_n16 / r6_n19 (ALL_ZERO_BAD)
