# Sweep #28872 — Causally De-duplicated On-Policy Distillation (`arXiv:2612.08461`, Cycle #3301)

- **Date:** 2026-12-10
- **Paper:** *Causally De-duplicated On-Policy Distillation*, `arXiv:2612.08461` (`Machine Learning (cs.LG)`)
- **Contribution:** [#25886 — `contributions/2026-12-10_causal_dedup_distillation/NOTE.md`](../contributions/2026-12-10_causal_dedup_distillation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28777` | **Verifier SHA-256:** `04fc9461feb703d55b0e83501dc0a8e0350165f4c07a4eab45a5f99b1b72f267`
- **Verification:** **CLEAN PASS** — `python -W error verify_causal_dedup_distillation.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CausalDedupDistillation.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q distillation suites confirming MC+amortized triangle bound rho_r = 2/25, margin recovery, and shadow-length threshold counts
- Formalized 20 Init-only Lean 4.36.0 theorems including selector_regret_bound, strict_margin_forces_recovery, and triangle_error_upper (ALL_ZERO_BAD)
