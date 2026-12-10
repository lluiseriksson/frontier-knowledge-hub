# Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers (`arXiv:2612.15491`)

- **Cycle:** `#3356` | **Contrib:** `#25941` | **Sweep:** `#28927`
- **Opportunity ID:** `OPP-2026-12-10-28832`
- **Domain:** `Machine Learning (cs.LG); Artificial Intelligence (cs.AI); Computation and Language (cs.CL)`
- **Python Verifier (`-W error`):** [`verify_contrastive_worse_teacher_distill.py`](./verify_contrastive_worse_teacher_distill.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=25cc908e12f565b497799acc65f4dacaf9527d9ac2cabd0b89d417c0eff5c3fd`
- **Lean 4.36.0 Module:** [`ContrastiveWorseTeacherDistill.lean`](./ContrastiveWorseTeacherDistill.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies closed-form KL-regularized optimal student Boltzmann reweighting & reward order preservation (eq:rx_closedform, eq:rx_order_R), Bradley-Terry win-rate conservation W(pi_1 > pi_0) + W(pi_0 > pi_1) = 1 (def:wr), and SSR asymmetry (def:ssr).

- Verified 3 exact-Q contrastive distillation suites confirming Boltzmann normalization, strict log-ratio order preservation, and Bradley-Terry win-rate symmetry
- Formalized 20 Init-only Lean 4.36.0 theorems including contrastive_order_equivalence, bradley_terry_complement, and teacher_contrast_shift_invariant (ALL_ZERO_BAD)
