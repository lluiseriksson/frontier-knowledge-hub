# Learning Acoustic Scene Decomposition (`arXiv:2612.17263`)

- **Cycle:** `#3513` | **Contrib:** `#27268` | **Sweep:** `#30419`
- **Opportunity ID:** `OPP-2026-12-11-30324`
- **Domain:** `Sound (cs.SD); Artificial Intelligence (cs.AI); Machine Learning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_ascend_acoustic_scene_decomposition.py`](./verify_ascend_acoustic_scene_decomposition.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d82b8db7625c92b3c3317264ca6ca3aa9f71a925772b07a4a4d7882bf654769b`
- **Lean 4.36.0 Module:** [`AscendAcousticSceneDecomposition.lean`](./AscendAcousticSceneDecomposition.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies ASCEND joint RIR + multi-source acoustic inverse model y = sum r_n * d_n + a + eta (eq:forward_model) via exact discrete convolution linearity & length len(r*d) = len(r) + len(d) - 1, convex time/STFT consistency gradient blend (eq:cgs_gradient), and flow-step bounds.

- Verified 3 exact-Q acoustic-inverse suites confirming exact discrete convolution linearity, convex CGS time/frequency blending, and diffusion noise schedules
- Formalized 20 Init-only Lean 4.36.0 theorems including conv_length_formula, cgs_gradient_identity_on_equal, and guidance_step_subtract_nonneg (ALL_ZERO_BAD)
