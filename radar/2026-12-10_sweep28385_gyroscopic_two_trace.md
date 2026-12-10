# Sweep #28385 — A Two-Trace Criterion for Gyroscopic Stabilization: Orthogonal Compression and Uniform Decay Margins (`arXiv:2612.08600`, Cycle #3259)

- **Date:** 2026-12-10
- **Paper:** *A Two-Trace Criterion for Gyroscopic Stabilization: Orthogonal Compression and Uniform Decay Margins*, `arXiv:2612.08600` (`Artificial Intelligence / Systems and Control (cs.AI; eess.SY)`)
- **Contribution:** [#25514 — `contributions/2026-12-10_gyroscopic_two_trace/NOTE.md`](../contributions/2026-12-10_gyroscopic_two_trace/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28290` | **Verifier SHA-256:** `b2ad94ff520e5acbf370b36f5506b92a6a1ada2173dbbd8d7d133371c9256807`
- **Verification:** **CLEAN PASS** — `python -W error verify_gyroscopic_two_trace.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GyroscopicTwoTrace.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q gyroscopic stabilization suites distinguishing T>0 & S<0 vs T=4 & S=1, simultaneous Rayleigh line compression, and exact coercive trace value 17
- Formalized 20 Init-only Lean 4.36.0 theorems including two_by_two_trace_square_det, skew_frobenius_norm_nonneg, and gyro_coupling_anti_comm (ALL_ZERO_BAD)
