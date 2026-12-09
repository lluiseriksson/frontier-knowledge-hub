# Sweep #21635 — Temperature Guidance For Robust Reward Conditioning In Diffusion Planning (`arXiv:2612.11086`, Cycle #2293)

- **Date:** 2026-12-09
- **Paper:** *Temperature Guidance For Robust Reward Conditioning In Diffusion Planning*, `arXiv:2612.11086` (`Diffusion Planning & Classifier-Free Guidance (cs.LG, cs.AI, cs.RO)`)
- **Contribution:** [#19639 — `contributions/2026-12-09_diffusion_cfg_affine_guidance/NOTE.md`](../contributions/2026-12-09_diffusion_cfg_affine_guidance/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-21665` | **Verifier SHA-256:** `34e9d685a2d943ef034942d73ff921905e7661595c3fb7f3336da2c66c079728`
- **Verification:** **CLEAN PASS** — `python -W error verify_diffusion_cfg_affine_guidance.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DiffusionCfgAffineGuidance.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q CFG temperature/guidance sweeps across interpolation (0 <= s <= 1) and extrapolation regimes
- Formalized 20 Init-only Lean 4.36.0 theorems including cfgComb_eq_shift, cfgComb_diff_s, and cfgComb_extrap_ge_dc (ALL_ZERO_BAD)
