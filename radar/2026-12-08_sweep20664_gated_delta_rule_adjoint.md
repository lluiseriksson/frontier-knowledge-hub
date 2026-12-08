# Sweep #20664 — Cross-Token Linear Adapter Modules for Efficient Text-to-Image Finetuning of Diffusion Transformers (`arXiv:2612.11251`, Cycle #2212)

- **Date:** 2026-12-08
- **Paper:** *Cross-Token Linear Adapter Modules for Efficient Text-to-Image Finetuning of Diffusion Transformers*, `arXiv:2612.11251` (`Diffusion Transformer Linear Adapters & Gated Delta Rules (cs.CV, cs.AI)`)
- **Contribution:** [#18878 — `contributions/2026-12-08_gated_delta_rule_adjoint/NOTE.md`](../contributions/2026-12-08_gated_delta_rule_adjoint/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20694` | **Verifier SHA-256:** `5a790519eda3db6e31a6ab9d4a46a6c01bf66d469a92f99f05185b36b4d8c638`
- **Verification:** **CLEAN PASS** — `python -W error verify_gated_delta_rule_adjoint.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GatedDeltaRuleAdjoint.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q gated delta steps confirming adjoint update equivalence and linear residual error damping
- Formalized 20 Init-only Lean 4.36.0 theorems including gdr_two_forms_eq, gdr_err_contraction, and gdr_full_step (ALL_ZERO_BAD)
