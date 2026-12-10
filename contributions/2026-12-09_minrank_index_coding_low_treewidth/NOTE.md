# Efficient Algorithms for Minrank and Index Coding for Low-Treewidth Graphs (`arXiv:2612.09939`)

- **Cycle:** `#2768` | **Contrib:** `#22788` | **Sweep:** `#25224`
- **Opportunity ID:** `OPP-2026-12-09-25129`
- **Domain:** `Complexity & Index Coding, Low-Treewidth Minrank Enumerators (cs.DS, cs.CC)`
- **Python Verifier (`-W error`):** [`verify_minrank_index_coding.py`](./verify_minrank_index_coding.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=7da16983b0b1a67756997694d012e53c739274bad63c4953888e9f3a6e4b5eae`
- **Lean 4.36.0 Module:** [`lean/MinrankIndexCodingTreewidth.lean`](./lean/MinrankIndexCodingTreewidth.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies F_2 rank enumerator multiplicativity Z_{K2+K2} = z^2 + 6z^3 + 9z^4, 6x6 block-separator Schur rank (2+2+1=5), and C_5 index sandwich.

- Verified 3 exact-F_2 suites covering all 16 union matrices (Z^2={2:1,3:6,4:9}), exact 6x6 Schur rank formula (5), and C_5 index coding bounds (2,3,5)
- Formalized 20 Init-only Lean 4.36.0 theorems including enumPoly2_mul_identity, sepRankFormula_no_null_space, and indexSandwich_trans (ALL_ZERO_BAD)
