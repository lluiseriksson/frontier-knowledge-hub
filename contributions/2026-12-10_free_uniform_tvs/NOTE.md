# Completeness and embeddings of free uniform topological vector spaces (`arXiv:2612.08516`)

- **Cycle:** `#3287` | **Contrib:** `#25872` | **Sweep:** `#28858`
- **Opportunity ID:** `OPP-2026-12-10-28763`
- **Domain:** `General Topology (math.GN)`
- **Python Verifier (`-W error`):** [`verify_free_uniform_tvs.py`](./verify_free_uniform_tvs.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e5277d19e61301869cb0756ea741586279acc7c9057ea96e384e48661ccaa37b`
- **Lean 4.36.0 Module:** [`FreeUniformTvs.lean`](./FreeUniformTvs.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies bounded F-seminorm p(u) = |u|/(1+|u|) < 1 triangle inequality (l:mask), exact McShane-Whitney L-Lipschitz extension [1/4, 3/4, 3/4] bounded in [0, 1] (l:mask), and Graev reduced-word length filtration monotonicity (l:layers, l:boundedpieces).

- Verified 3 exact-Q topological vector space suites confirming bounded F-seminorm subadditivity, McShane-Whitney Lipschitz truncation, and Graev filtration order
- Formalized 20 Init-only Lean 4.36.0 theorems including f_seminorm_subadd_denom, f_seminorm_quotient_le_one, and lipschitz_gap_nonneg (ALL_ZERO_BAD)
