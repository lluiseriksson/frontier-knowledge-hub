# Sweep #25206 — Depth as a Unified Knob: Hidden-State Rotation Co-Governs Reasoning and Safety in Loop LMs (`arXiv:2612.09976`, Cycle #2750)

- **Date:** 2026-12-09
- **Paper:** *Depth as a Unified Knob: Hidden-State Rotation Co-Governs Reasoning and Safety in Loop LMs*, `arXiv:2612.09976` (`Computation and Language, Orthogonal Procrustes Loop-LM Rotations (cs.CL, cs.CY)`)
- **Contribution:** [#22770 — `contributions/2026-12-09_loop_lm_procrustes_rotation/NOTE.md`](../contributions/2026-12-09_loop_lm_procrustes_rotation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25111` | **Verifier SHA-256:** `acc4bd93545e9e641075c891e59a2e60340add182830787ff5bc6b9fa938c0c6`
- **Verification:** **CLEAN PASS** — `python -W error verify_loop_lm_rotation.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LoopLMProcrustesRotation.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering rational Householder O(3) conservation (137/16), refusal difference-in-differences (1/3), and margin invariance (4)
- Formalized 20 Init-only Lean 4.36.0 theorems including rot2_norm_preserves, rot2_dot_preserves, and householder_parallel_neg (ALL_ZERO_BAD)
