# Learning to Inherit: Distillation-Resilient Watermarking for Text-to-Image Diffusion Models (`arXiv:2612.09348`)

- **Cycle:** `#2989` | **Contrib:** `#24134` | **Sweep:** `#26780`
- **Opportunity ID:** `OPP-2026-12-10-26685`
- **Domain:** `Cryptography and Security & Diffusion Watermarking (cs.CR)`
- **Python Verifier (`-W error`):** [`verify_distillation_watermark.py`](./verify_distillation_watermark.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f2a12e497b10009e5a406ad43e5611624837fd098f7cdbfc60f2a8673`
- **Lean 4.36.0 Module:** [`DistillationWatermarking.lean`](./DistillationWatermarking.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Pythagorean diffusion recovery z0 = (z_t - b*eps)/a eq:regular_latent_estimation, alignment proportionality a*(z0_hat_theta - z0_hat_vartheta) = b*(eps_vartheta - eps_theta) eq:regular_latent_alignment, and orthogonal variance preservation.

- Verified 3 exact-Q suites covering Pythagorean (3/5,4/5) & (5/13,12/13) schedules, exact clean-latent alignment scaling, and orthogonal L2 norm conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including latent_alignment_sq_cleared, orthogonal_variance_expansion, and trigger_clean_noise_triangle (ALL_ZERO_BAD)
