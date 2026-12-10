# Reciprocal Label Diffusion for Learning with Noisy Labels (`arXiv:2612.08537`)

- **Cycle:** `#3279` | **Contrib:** `#25864` | **Sweep:** `#28850`
- **Opportunity ID:** `OPP-2026-12-10-28755`
- **Domain:** `Machine Learning / AI / Computer Vision (cs.LG; cs.AI; cs.CV)`
- **Python Verifier (`-W error`):** [`verify_reciprocal_label_diffusion.py`](./verify_reciprocal_label_diffusion.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=050495dc4d21116d3c06e0d6ae429d1af8c5f5867c58f989b998c3567f06d632`
- **Lean 4.36.0 Module:** [`ReciprocalLabelDiffusion.lean`](./ReciprocalLabelDiffusion.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact (3, 4, 5) Pythagorean diffusion schedule alpha_bar_t = 9/25 forward/reverse denoised logit recovery z0_hat == z0 (eq:denoised_logits), exact DDPM reverse mean [41/32, -3/32, 13/16] (eq:mu), and probability guidance loss 3/50 >= 0 (eq:guidance_loss).

- Verified 3 exact-Q label-diffusion suites confirming zero-float Pythagorean (3/5, 4/5) denoised logit recovery, exact DDPM reverse mean, and probability simplex guidance MSE
- Formalized 20 Init-only Lean 4.36.0 theorems including pythagorean_schedule_three_four_five, denoising_logit_exact_recovery, and guidance_loss_nonneg (ALL_ZERO_BAD)
