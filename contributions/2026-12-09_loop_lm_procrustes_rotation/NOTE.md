# Depth as a Unified Knob: Hidden-State Rotation Co-Governs Reasoning and Safety in Loop LMs (`arXiv:2612.09976`)

- **Cycle:** `#2750` | **Contrib:** `#22770` | **Sweep:** `#25206`
- **Opportunity ID:** `OPP-2026-12-09-25111`
- **Domain:** `Computation and Language, Orthogonal Procrustes Loop-LM Rotations (cs.CL, cs.CY)`
- **Python Verifier (`-W error`):** [`verify_loop_lm_rotation.py`](./verify_loop_lm_rotation.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=acc4bd93545e9e641075c891e59a2e60340add182830787ff5bc6b9fa938c0c6`
- **Lean 4.36.0 Module:** [`lean/LoopLMProcrustesRotation.lean`](./lean/LoopLMProcrustesRotation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Procrustes R in O(d) norm preservation across depth iterations (137/16), refusal DiD shift bounds (1/3), and linear margin invariance (4).

- Verified 3 exact-Q suites covering rational Householder O(3) conservation (137/16), refusal difference-in-differences (1/3), and margin invariance (4)
- Formalized 20 Init-only Lean 4.36.0 theorems including rot2_norm_preserves, rot2_dot_preserves, and householder_parallel_neg (ALL_ZERO_BAD)
