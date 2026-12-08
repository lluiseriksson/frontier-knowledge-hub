# Batched Grover Search for Problems in Computational Geometry (`arXiv:2612.11694`)

- **Cycle:** `#2012` | **Contrib:** `#18523` | **Sweep:** `#20019`
- **Opportunity ID:** `OPP-2026-12-08-20049`
- **Domain:** `Quantum Computational Geometry (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_batched_grover_geometry.py`](./verify_batched_grover_geometry.py) — `CHECKS=27`, `OVERALL: ALL PASS`, `CERT_SHA256=ceb7b1304b97a2c11719f06c70a451525acefcb382a5f99b32e6ccb49b32912b`
- **Lean 4.36.0 Module:** [`lean/BatchedGroverGeometry.lean`](./lean/BatchedGroverGeometry.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Certifies multi-oracle F_2 phase-kickback composition, k-batched Grover query-product amortization m*k <= (m+k)^2/4, and planar Pareto dominance order.

- Verified 27 exact F_2 batched oracle kickback sums, query amortization bounds, and 2D Pareto maxima/hull invariants
- Formalized 20 Init-only Lean 4.36.0 theorems including batchPhaseXor_assoc, amGmGap_eq_diff_sq, and amGmGap_nonneg (ALL_ZERO_BAD)
