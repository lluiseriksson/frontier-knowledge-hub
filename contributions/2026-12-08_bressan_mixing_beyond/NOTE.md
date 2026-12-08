# Mixing estimates beyond Bressan's conjecture (`arXiv:2612.11075`)

- **Cycle:** `#1911` | **Contrib:** `#18422` | **Sweep:** `#19918`
- **Opportunity ID:** `OPP-2026-12-08-19948`
- **Domain:** `Fluid Mixing & Transport PDEs (math.AP)`
- **Python Verifier (`-W error`):** [`verify_bressan_mixing_beyond.py`](./verify_bressan_mixing_beyond.py) — `CHECKS=67`, `OVERALL: ALL PASS`, `CERT_SHA256=27ebabc2ba5b35b8100f050ff1de523b09ef422d8bc05d0df216400f0132a7bb`
- **Lean 4.36.0 Module:** [`lean/BressanMixingBeyond.lean`](./lean/BressanMixingBeyond.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves quantitative half-torus stripe mixing bounds beyond Bressan's conjecture via Frobenius row-contraction inequalities |v| - n.v <= D/a, tangent slicing, and local marginal bounds.

- Verified exact Q Frobenius row-contraction matrices |F|_F^2 in Z, Cauchy-Schwarz defect D = m - H:F >= 0, Jacobian slice invariance, and local marginal bounds
- Formalized 20 Init-only Lean 4.36.0 theorems for Frobenius row-contraction margins, tangent Jacobian symmetry, and mixing density ordering (ALL_ZERO_BAD)
