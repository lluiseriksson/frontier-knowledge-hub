# Temperature Guidance For Robust Reward Conditioning In Diffusion Planning (`arXiv:2612.11086`)

- **Cycle:** `#2293` | **Contrib:** `#19639` | **Sweep:** `#21635`
- **Opportunity ID:** `OPP-2026-12-09-21665`
- **Domain:** `Diffusion Planning & Classifier-Free Guidance (cs.LG, cs.AI, cs.RO)`
- **Python Verifier (`-W error`):** [`verify_diffusion_cfg_affine_guidance.py`](./verify_diffusion_cfg_affine_guidance.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=34e9d685a2d943ef034942d73ff921905e7661595c3fb7f3336da2c66c079728`
- **Lean 4.36.0 Module:** [`lean/DiffusionCfgAffineGuidance.lean`](./lean/DiffusionCfgAffineGuidance.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies CFG affine guidance identity (u - s)*d0 + s*dc = u*d0 + s*(dc - d0), convexity vs extrapolation envelopes, and quadratic target risk split.

- Verified 3 exact-Q CFG temperature/guidance sweeps across interpolation (0 <= s <= 1) and extrapolation regimes
- Formalized 20 Init-only Lean 4.36.0 theorems including cfgComb_eq_shift, cfgComb_diff_s, and cfgComb_extrap_ge_dc (ALL_ZERO_BAD)
