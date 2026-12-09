# Make Each Mistake Only Once: Certified Lifting of Reasoning Nogoods across Problems (`arXiv:2612.10620`)

- **Cycle:** `#2514` | **Contrib:** `#21019` | **Sweep:** `#23190`
- **Opportunity ID:** `OPP-2026-12-09-22716`
- **Domain:** `Automated Reasoning, Certified Stencil Nogoods & Antichain Subsumption (cs.CL)`
- **Python Verifier (`-W error`):** [`verify_certified_nogood_antichain.py`](./verify_certified_nogood_antichain.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d2b75907f287ce6a56e981018d2499ac61acfbe512cf8444d3119e607be4eee9`
- **Lean 4.36.0 Module:** [`lean/CertifiedNogoodAntichain.lean`](./lean/CertifiedNogoodAntichain.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies certified stencil antichain invariance under merging, zero-false-prune nogood soundness, and exact search-tree node speedup 8/5.

- Verified 3 exact-Q antichain subsumption merge reduction, finite-assignment soundness, and search speedup ratio checks
- Formalized 20 Init-only Lean 4.36.0 theorems including antichain_merge_shrinks, exact_match_side_cond, and pruned_gain_monotone (ALL_ZERO_BAD)
