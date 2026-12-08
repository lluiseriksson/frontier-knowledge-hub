# Sweep #21160 — Where, When, and How to Steer Diffusion Language Models (`arXiv:2612.11158`, Cycle #2263)

- **Date:** 2026-12-08
- **Paper:** *Where, When, and How to Steer Diffusion Language Models*, `arXiv:2612.11158` (`Discrete Diffusion Language Model Activation Steering (cs.CL, cs.AI)`)
- **Contribution:** [#19199 — `contributions/2026-12-08_diffusion_lm_affine_steering/NOTE.md`](../contributions/2026-12-08_diffusion_lm_affine_steering/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-21190` | **Verifier SHA-256:** `4c55875ec48d0a77496c8563a69eb2269533c874b6218bea3f8e6173598e6566`
- **Verification:** **CLEAN PASS** — `python -W error verify_diffusion_lm_affine_steering.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DiffusionLmAffineSteering.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q affine gating hidden-state perturbations confirming quadratic steering displacement and penalty non-negativity
- Formalized 20 Init-only Lean 4.36.0 theorems including steerShift2_factored, steerPen_scale_alpha, and steerShift2_mono_alpha (ALL_ZERO_BAD)
