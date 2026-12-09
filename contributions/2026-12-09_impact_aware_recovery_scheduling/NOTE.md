# IAR: Impact-Aware Recovery Scheduling for Resource-Constrained ML Feature Pipelines (`arXiv:2612.10057`)

- **Cycle:** `#2715` | **Contrib:** `#22320` | **Sweep:** `#24726`
- **Opportunity ID:** `OPP-2026-12-09-24631`
- **Domain:** `Machine Learning Systems, Feature Pipeline Recovery Scheduling (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_impact_aware_recovery.py`](./verify_impact_aware_recovery.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9461b25851f557612fcb71d22bac5dd4e34a5633afd4c4b988175a7a56920c2b`
- **Lean 4.36.0 Module:** [`lean/ImpactAwareRecoveryScheduling.lean`](./lean/ImpactAwareRecoveryScheduling.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exhaustive Smith-rule CQL optimality (best CQL=197), telescoping marginal validation gains (13/10), and clamped recovery residuals.

- Verified 3 exact-Q suites over all 4! permutation schedules (CQL=197), adjacent swap gaps c_i*Delta_j - c_j*Delta_i, and ratio comparisons
- Formalized 20 Init-only Lean 4.36.0 theorems including smith_swap_optimal, pairSwapGap_identity, and marginalImpact_telescoping (ALL_ZERO_BAD)
