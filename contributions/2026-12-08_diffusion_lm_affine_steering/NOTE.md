# Where, When, and How to Steer Diffusion Language Models (`arXiv:2612.11158`)

- **Cycle:** `#2263` | **Contrib:** `#19199` | **Sweep:** `#21160`
- **Opportunity ID:** `OPP-2026-12-08-21190`
- **Domain:** `Discrete Diffusion Language Model Activation Steering (cs.CL, cs.AI)`
- **Python Verifier (`-W error`):** [`verify_diffusion_lm_affine_steering.py`](./verify_diffusion_lm_affine_steering.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=4c55875ec48d0a77496c8563a69eb2269533c874b6218bea3f8e6173598e6566`
- **Lean 4.36.0 Module:** [`lean/DiffusionLmAffineSteering.lean`](./lean/DiffusionLmAffineSteering.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies affine hidden-state steering norm ||h_tilde - h||^2 = alpha^2 ||d||^2 and L2 steering penalty gamma * alpha^2 >= 0.

- Verified 3 exact-Q affine gating hidden-state perturbations confirming quadratic steering displacement and penalty non-negativity
- Formalized 20 Init-only Lean 4.36.0 theorems including steerShift2_factored, steerPen_scale_alpha, and steerShift2_mono_alpha (ALL_ZERO_BAD)
