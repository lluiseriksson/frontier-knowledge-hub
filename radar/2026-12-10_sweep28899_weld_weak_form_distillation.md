# Sweep #28899 — WeLD: Label-Free Distillation of Weak-Form Estimators for Physical World Models (`arXiv:2612.08407`, Cycle #3328)

- **Date:** 2026-12-10
- **Paper:** *WeLD: Label-Free Distillation of Weak-Form Estimators for Physical World Models*, `arXiv:2612.08407` (`Machine Learning (cs.LG)`)
- **Contribution:** [#25913 — `contributions/2026-12-10_weld_weak_form_distillation/NOTE.md`](../contributions/2026-12-10_weld_weak_form_distillation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28804` | **Verifier SHA-256:** `2efd300448e1081536047e4099c2298cea296ac077aa8dcb8eb0851e1c8222b7`
- **Verification:** **CLEAN PASS** — `python -W error verify_weld_weak_form_distillation.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true WeldWeakFormDistillation.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q physics-informed ML suites confirming Galerkin scale invariance, SNR bounded mapping, and EB convex bias decomposition
- Formalized 20 Init-only Lean 4.36.0 theorems including eb_decomp_identity, snr_feature_strict_upper, and scale_invariance_mult (ALL_ZERO_BAD)
