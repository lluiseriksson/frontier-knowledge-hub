# A Two-Trace Criterion for Gyroscopic Stabilization: Orthogonal Compression and Uniform Decay Margins (`arXiv:2612.08600`)

- **Cycle:** `#3259` | **Contrib:** `#25514` | **Sweep:** `#28385`
- **Opportunity ID:** `OPP-2026-12-10-28290`
- **Domain:** `Artificial Intelligence / Systems and Control (cs.AI; eess.SY)`
- **Python Verifier (`-W error`):** [`verify_gyroscopic_two_trace.py`](./verify_gyroscopic_two_trace.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b2ad94ff520e5acbf370b36f5506b92a6a1ada2173dbbd8d7d133371c9256807`
- **Lean 4.36.0 Module:** [`GyroscopicTwoTrace.lean`](./GyroscopicTwoTrace.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies two-trace stabilization positivity T = tr(D) = 4 > 0, S = tr(ADA) = 1 > 0 on indefinite D=diag(1,-1,4) (thm:main), simultaneous Rayleigh line-split 0 < f < T and 0 < h < S (lem:line), and coercive trace-determinant identity tr(K) + ((tr D)^2 - tr(D^2) + ||G||_F^2)/2 = 17 (eq:coercive).

- Verified 3 exact-Q gyroscopic stabilization suites distinguishing T>0 & S<0 vs T=4 & S=1, simultaneous Rayleigh line compression, and exact coercive trace value 17
- Formalized 20 Init-only Lean 4.36.0 theorems including two_by_two_trace_square_det, skew_frobenius_norm_nonneg, and gyro_coupling_anti_comm (ALL_ZERO_BAD)
