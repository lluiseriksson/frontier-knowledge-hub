# Sweep #26780 — Learning to Inherit: Distillation-Resilient Watermarking for Text-to-Image Diffusion Models (`arXiv:2612.09348`, Cycle #2989)

- **Date:** 2026-12-10
- **Paper:** *Learning to Inherit: Distillation-Resilient Watermarking for Text-to-Image Diffusion Models*, `arXiv:2612.09348` (`Cryptography and Security & Diffusion Watermarking (cs.CR)`)
- **Contribution:** [#24134 — `contributions/2026-12-10_distillation_watermarking/NOTE.md`](../contributions/2026-12-10_distillation_watermarking/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26685` | **Verifier SHA-256:** `f2a12e497b10009e5a406ad43e5611624837fd098f7cdbfc60f2a8673`
- **Verification:** **CLEAN PASS** — `python -W error verify_distillation_watermark.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DistillationWatermarking.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering Pythagorean (3/5,4/5) & (5/13,12/13) schedules, exact clean-latent alignment scaling, and orthogonal L2 norm conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including latent_alignment_sq_cleared, orthogonal_variance_expansion, and trigger_clean_noise_triangle (ALL_ZERO_BAD)
