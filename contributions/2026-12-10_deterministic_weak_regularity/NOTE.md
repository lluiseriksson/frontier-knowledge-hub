# A Faster Deterministic Weak Regularity Lemma (`arXiv:2612.09343`)

- **Cycle:** `#2992` | **Contrib:** `#24137` | **Sweep:** `#26783`
- **Opportunity ID:** `OPP-2026-12-10-26688`
- **Domain:** `Data Structures, Graph Algorithms & Optimization (cs.DS; math.OC)`
- **Python Verifier (`-W error`):** [`verify_weak_regularity.py`](./verify_weak_regularity.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5546d576cd3a8e5adb38f4aaa942e8b90b2284ec97e1263977e882c9e75066d0`
- **Lean 4.36.0 Module:** [`DeterministicWeakRegularity.lean`](./DeterministicWeakRegularity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies cut-norm domination by L1 and n*||R||_F lem:spectral_cut_norm_relation, singular-value spectral slack inequality eq:approx_spectral, and Mirror Descent regret bound eq:md.

- Verified 3 exact-Q suites covering 3x3 max cut-rectangle norms vs Frobenius/spectral bounds, singular-value slack, and Mirror Descent regret upper bound
- Formalized 20 Init-only Lean 4.36.0 theorems including cut_cs_two_entry, spectral_norm_sq_slack_lower, and norm_sigma_half_chain (ALL_ZERO_BAD)
