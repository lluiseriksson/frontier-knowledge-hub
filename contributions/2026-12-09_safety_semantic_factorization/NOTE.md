# Beyond the Verdict: Measuring the Effect of Semantic Factorization of Safety Judgment (`arXiv:2612.10286`)

- **Cycle:** `#2626` | **Contrib:** `#21861` | **Sweep:** `#24192`
- **Opportunity ID:** `OPP-2026-12-09-24097`
- **Domain:** `Computation and Language & LLM Safety Evaluation (cs.CL, cs.LG)`
- **Python Verifier (`-W error`):** [`verify_safety_semantic_factorization.py`](./verify_safety_semantic_factorization.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9074b9d1fa7232f29fbcce095e476478b94dc1b2c1ad3ac64cabe71b6d363a6f`
- **Lean 4.36.0 Module:** [`lean/SafetySemanticFactorization.lean`](./lean/SafetySemanticFactorization.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies counterfactual safety verdict partitions C_viol + A_robust <= 1 (opposite labels), R_flip + A_robust <= 1 (same labels), and recovery bounds.

- Verified 3 exact-Q counterfactual opposite-label, same-label flip, and cluster conditional recovery (5/8) checks
- Formalized 20 Init-only Lean 4.36.0 theorems including opp_labels_disjoint, same_labels_disjoint, and recovery_weighted_lower (ALL_ZERO_BAD)
