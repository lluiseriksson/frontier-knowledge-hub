# Two-distance embeddings in R^d with fixed clique covering number (`arXiv:2612.17329`)

- **Cycle:** `#3462` | **Contrib:** `#27217` | **Sweep:** `#30368`
- **Opportunity ID:** `OPP-2026-12-11-30273`
- **Domain:** `Combinatorics (math.CO); Metric Geometry (math.MG)`
- **Python Verifier (`-W error`):** [`verify_two_distance_clique_covering.py`](./verify_two_distance_clique_covering.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=af5dc8b105fa9807d188143bb54a2f1514f53a582c430466b0b5b3277d1d6a1b`
- **Lean 4.36.0 Module:** [`TwoDistanceCliqueCovering.lean`](./TwoDistanceCliqueCovering.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact thm:two-point equivalence n(k - s^2 + 1) = (k - s + 1)^2 (eq:n-explicit/eq:n-explicit-rewritten) with exact solutions (s=2,k=4,n=9), (s=3,k=10,n=32), (s=3,k=11,n=27), LRS ratio integrality s = a^2/(a^2 - 1), and explicit R^1/R^2 two-distance certificates.

- Verified 3 exact-Q two-distance geometry suites confirming thm:two-point Diophantine factorization, LRS integrality identities, and finite two-distance certificates
- Formalized 20 Init-only Lean 4.36.0 theorems including two_point_eq_rewritten_identity, two_point_n32_s3_k10, and multi_clique_c_ge_4_improves (ALL_ZERO_BAD)
