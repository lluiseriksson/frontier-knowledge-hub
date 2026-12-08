# Tracing Predicted-Noise Changes for Diffusion Data Attribution (`arXiv:2612.11381`)

- **Cycle:** `#2163` | **Contrib:** `#18829` | **Sweep:** `#20615`
- **Opportunity ID:** `OPP-2026-12-08-20645`
- **Domain:** `Diffusion Training Data Attribution & Noise Trajectories (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_diffusion_pint_attribution_sum.py`](./verify_diffusion_pint_attribution_sum.py) — `CHECKS=2`, `OVERALL: ALL PASS`, `CERT_SHA256=e1aaff0e20b45ff0554af7db94bf8b0a826ecfd6f14dcef3f5673b4be6828e3c`
- **Lean 4.36.0 Module:** [`lean/DiffusionPintAttributionSum.lean`](./lean/DiffusionPintAttributionSum.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies checkpoint PINT Jacobian-gradient accumulation linearity and expected squared-norm attribution positivity.

- Verified 2 exact-Q multi-checkpoint diffusion noise-trajectory PINT vectors and strictly nonnegative expected L2 attribution scores
- Formalized 20 Init-only Lean 4.36.0 theorems including pintStep_add_lr, pintStep_add_grad, and pintScore_nonneg (ALL_ZERO_BAD)
