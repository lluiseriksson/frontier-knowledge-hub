# Sweep #20019 — Batched Grover Search for Problems in Computational Geometry (`arXiv:2612.11694`, Cycle #2012)

- **Date:** 2026-12-08
- **Paper:** *Batched Grover Search for Problems in Computational Geometry*, `arXiv:2612.11694` (`Quantum Computational Geometry (quant-ph)`)
- **Contribution:** [#18523 — `contributions/2026-12-08_batched_grover_geometry/NOTE.md`](../contributions/2026-12-08_batched_grover_geometry/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20049` | **Verifier SHA-256:** `ceb7b1304b97a2c11719f06c70a451525acefcb382a5f99b32e6ccb49b32912b`
- **Verification:** **CLEAN PASS** — `python -W error verify_batched_grover_geometry.py` -> `CHECKS=27`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BatchedGroverGeometry.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 27 exact F_2 batched oracle kickback sums, query amortization bounds, and 2D Pareto maxima/hull invariants
- Formalized 20 Init-only Lean 4.36.0 theorems including batchPhaseXor_assoc, amGmGap_eq_diff_sq, and amGmGap_nonneg (ALL_ZERO_BAD)
