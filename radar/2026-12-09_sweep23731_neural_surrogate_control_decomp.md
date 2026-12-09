# Sweep #23731 — On the Reliability of Neural Surrogates for Control: From Closed-Loop Data (`arXiv:2612.10341`, Cycle #2610)

- **Date:** 2026-12-09
- **Paper:** *On the Reliability of Neural Surrogates for Control: From Closed-Loop Data*, `arXiv:2612.10341` (`Artificial Intelligence & Closed-Loop Control Surrogates (cs.AI)`)
- **Contribution:** [#21500 — `contributions/2026-12-09_neural_surrogate_control_decomp/NOTE.md`](../contributions/2026-12-09_neural_surrogate_control_decomp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23636` | **Verifier SHA-256:** `c0421ecffd329d7f335358044ce3b99b7337a74b054079f82dbb56d93dad8556`
- **Verification:** **CLEAN PASS** — `python -W error verify_neural_surrogate_control_decomp.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NeuralSurrogateControlDecomp.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q closed-loop telescoping, orthogonal residual projection (c=10/9), and off-log ambiguity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including action_resp_additive, decomp_step_sum2, and on_graph_ambiguity_gap (ALL_ZERO_BAD)
