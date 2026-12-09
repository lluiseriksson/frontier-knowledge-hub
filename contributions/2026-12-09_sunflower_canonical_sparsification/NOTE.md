# After ETH: Canonical Sparsification for Set Packing and Covering (`arXiv:2612.10660`)

- **Cycle:** `#2493` | **Contrib:** `#20998` | **Sweep:** `#23169`
- **Opportunity ID:** `OPP-2026-12-09-22695`
- **Domain:** `Fine-Grained Complexity & Canonical Set-Packing Sparsification (cs.DS, cs.DM)`
- **Python Verifier (`-W error`):** [`verify_sunflower_canonical_sparsification.py`](./verify_sunflower_canonical_sparsification.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f328157583a400f9a9fbc8841f6564adda02144413acdd7b9f5c2abe965c1bdc`
- **Lean 4.36.0 Module:** [`lean/SunflowerCanonicalSparsification.lean`](./lean/SunflowerCanonicalSparsification.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies canonical frequency-halving ratio |L|/D^r <= 1, binomial enumeration horizon min(n, d*r), and disjoint k-packing universe slack.

- Verified 3 exact-Q frequency halving, truncated binomial enumeration sum <= 2^n, and k*d <= n disjoint packing checks
- Formalized 20 Init-only Lean 4.36.0 theorems including union_cap_monotone_r, pack_disjoint_add, and degree_reduction_slack (ALL_ZERO_BAD)
