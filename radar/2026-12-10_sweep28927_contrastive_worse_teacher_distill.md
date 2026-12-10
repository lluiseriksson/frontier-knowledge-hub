# Sweep #28927 — Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers (`arXiv:2612.15491`, Cycle #3356)

- **Date:** 2026-12-10
- **Paper:** *Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers*, `arXiv:2612.15491` (`Machine Learning (cs.LG); Artificial Intelligence (cs.AI); Computation and Language (cs.CL)`)
- **Contribution:** [#25941 — `contributions/2026-12-10_contrastive_worse_teacher_distill/NOTE.md`](../contributions/2026-12-10_contrastive_worse_teacher_distill/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28832` | **Verifier SHA-256:** `25cc908e12f565b497799acc65f4dacaf9527d9ac2cabd0b89d417c0eff5c3fd`
- **Verification:** **CLEAN PASS** — `python -W error verify_contrastive_worse_teacher_distill.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ContrastiveWorseTeacherDistill.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q contrastive distillation suites confirming Boltzmann normalization, strict log-ratio order preservation, and Bradley-Terry win-rate symmetry
- Formalized 20 Init-only Lean 4.36.0 theorems including contrastive_order_equivalence, bradley_terry_complement, and teacher_contrast_shift_invariant (ALL_ZERO_BAD)
