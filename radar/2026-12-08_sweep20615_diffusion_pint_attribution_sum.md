# Sweep #20615 — Tracing Predicted-Noise Changes for Diffusion Data Attribution (`arXiv:2612.11381`, Cycle #2163)

- **Date:** 2026-12-08
- **Paper:** *Tracing Predicted-Noise Changes for Diffusion Data Attribution*, `arXiv:2612.11381` (`Diffusion Training Data Attribution & Noise Trajectories (cs.LG)`)
- **Contribution:** [#18829 — `contributions/2026-12-08_diffusion_pint_attribution_sum/NOTE.md`](../contributions/2026-12-08_diffusion_pint_attribution_sum/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20645` | **Verifier SHA-256:** `e1aaff0e20b45ff0554af7db94bf8b0a826ecfd6f14dcef3f5673b4be6828e3c`
- **Verification:** **CLEAN PASS** — `python -W error verify_diffusion_pint_attribution_sum.py` -> `CHECKS=2`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DiffusionPintAttributionSum.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 2 exact-Q multi-checkpoint diffusion noise-trajectory PINT vectors and strictly nonnegative expected L2 attribution scores
- Formalized 20 Init-only Lean 4.36.0 theorems including pintStep_add_lr, pintStep_add_grad, and pintScore_nonneg (ALL_ZERO_BAD)
