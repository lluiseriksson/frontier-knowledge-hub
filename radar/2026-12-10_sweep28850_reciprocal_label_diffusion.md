# Sweep #28850 — Reciprocal Label Diffusion for Learning with Noisy Labels (`arXiv:2612.08537`, Cycle #3279)

- **Date:** 2026-12-10
- **Paper:** *Reciprocal Label Diffusion for Learning with Noisy Labels*, `arXiv:2612.08537` (`Machine Learning / AI / Computer Vision (cs.LG; cs.AI; cs.CV)`)
- **Contribution:** [#25864 — `contributions/2026-12-10_reciprocal_label_diffusion/NOTE.md`](../contributions/2026-12-10_reciprocal_label_diffusion/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28755` | **Verifier SHA-256:** `050495dc4d21116d3c06e0d6ae429d1af8c5f5867c58f989b998c3567f06d632`
- **Verification:** **CLEAN PASS** — `python -W error verify_reciprocal_label_diffusion.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ReciprocalLabelDiffusion.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q label-diffusion suites confirming zero-float Pythagorean (3/5, 4/5) denoised logit recovery, exact DDPM reverse mean, and probability simplex guidance MSE
- Formalized 20 Init-only Lean 4.36.0 theorems including pythagorean_schedule_three_four_five, denoising_logit_exact_recovery, and guidance_loss_nonneg (ALL_ZERO_BAD)
