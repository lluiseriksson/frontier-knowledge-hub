# Optimal Dynamic Prevention in the Classical Risk Model (`arXiv:2612.10829`)

- **Cycle:** `#2401` | **Contrib:** `#20527` | **Sweep:** `#22633`
- **Opportunity ID:** `OPP-2026-12-09-22223`
- **Domain:** `Actuarial Dynamic Prevention & Ruin Control (q-fin.MF, q-fin.RM)`
- **Python Verifier (`-W error`):** [`verify_dynamic_prevention_risk.py`](./verify_dynamic_prevention_risk.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=608b19d6dfd8e164830a09135e8e03fb6bcadce9d73867f7cddd371f643cecc9`
- **Lean 4.36.0 Module:** [`lean/DynamicPreventionRisk.lean`](./lean/DynamicPreventionRisk.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Cramer-Lundberg dynamic prevention reserve drift c - p >= 0, Cox thinning survival bounds, and survival margin telescoping.

- Verified 3 exact-Q prevented reserve drift, HJB survival fraction monotonicity, and zero-prevention classical limit checks
- Formalized 20 Init-only Lean 4.36.0 theorems including surplusStep_ge_no_drift, surplusStep_anti_prev, and survMargin_add_split (ALL_ZERO_BAD)
