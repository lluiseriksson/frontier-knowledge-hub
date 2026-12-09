# Sweep #23184 — DNMPL: Dual-Negative Multimodal Prompt Learning for Few-Shot Out-of-Distribution Detection (`arXiv:2612.10632`, Cycle #2508)

- **Date:** 2026-12-09
- **Paper:** *DNMPL: Dual-Negative Multimodal Prompt Learning for Few-Shot Out-of-Distribution Detection*, `arXiv:2612.10632` (`Multimodal Prompt Learning & Dual-Negative OOD Detection (cs.CV)`)
- **Contribution:** [#21013 — `contributions/2026-12-09_dual_negative_ood_margin/NOTE.md`](../contributions/2026-12-09_dual_negative_ood_margin/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22710` | **Verifier SHA-256:** `90ba2803ce82f8334866329103f79ab0887c9764c894e1b321a5c86420e15da2`
- **Verification:** **CLEAN PASS** — `python -W error verify_dual_negative_ood_margin.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DualNegativeOodMargin.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q dual-negative denominator decomposition, pairwise ID/OOD energy ratio factorization, and orthogonality deviation checks
- Formalized 20 Init-only Lean 4.36.0 theorems including id_ood_margin_identity, energy_gap_monotone_left, and prompt_update_step (ALL_ZERO_BAD)
