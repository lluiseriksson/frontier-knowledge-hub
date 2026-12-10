# Separating Quantum Models in the Synchronous Tsirelson Problem (`arXiv:2612.09484`)

- **Cycle:** `#2933` | **Contrib:** `#24078` | **Sweep:** `#26724`
- **Opportunity ID:** `OPP-2026-12-10-26629`
- **Domain:** `Operator Algebras & Quantum Information (math.OA; quant-ph)`
- **Python Verifier (`-W error`):** [`verify_synchronous_tsirelson.py`](./verify_synchronous_tsirelson.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=47640f538c3ba1835aa05109d243747d110d9d14e8c6cf01a247420b70b779bb`
- **Lean 4.36.0 Module:** [`SynchronousTsirelsonModels.lean`](./SynchronousTsirelsonModels.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies synchronous binary correlation tables eq:binary-table on Pythagorean projections in D_fin(4), equal-trace projection square identity ||Y||_2^2 = 1/2 ||p - q||_2^2 lem:clock-pair in M_4(Q), and linear correlation functional convexity eq:four-functional toward the n=4 vs n=8 separation thm:main.

- Verified 3 exact-Q projection suites covering D_fin(4) binary tables, M_4(Q) clock-pair trace norms, and linear correlation functional mixing
- Formalized 20 Init-only Lean 4.36.0 theorems including binary_table_sum_one, binary_table_entry00_nonneg, and four_lt_eight_separation (ALL_ZERO_BAD)
