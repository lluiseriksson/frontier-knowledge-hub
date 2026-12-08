# Cross-Token Linear Adapter Modules for Efficient Text-to-Image Finetuning of Diffusion Transformers (`arXiv:2612.11251`)

- **Cycle:** `#2212` | **Contrib:** `#18878` | **Sweep:** `#20664`
- **Opportunity ID:** `OPP-2026-12-08-20694`
- **Domain:** `Diffusion Transformer Linear Adapters & Gated Delta Rules (cs.CV, cs.AI)`
- **Python Verifier (`-W error`):** [`verify_gated_delta_rule_adjoint.py`](./verify_gated_delta_rule_adjoint.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5a790519eda3db6e31a6ab9d4a46a6c01bf66d469a92f99f05185b36b4d8c638`
- **Lean 4.36.0 Module:** [`lean/GatedDeltaRuleAdjoint.lean`](./lean/GatedDeltaRuleAdjoint.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies equivalence alpha S(1 - beta) + beta v = alpha S + beta(v - alpha S) and exact residual contraction (1 - beta)(v - alpha S).

- Verified 3 exact-Q gated delta steps confirming adjoint update equivalence and linear residual error damping
- Formalized 20 Init-only Lean 4.36.0 theorems including gdr_two_forms_eq, gdr_err_contraction, and gdr_full_step (ALL_ZERO_BAD)
