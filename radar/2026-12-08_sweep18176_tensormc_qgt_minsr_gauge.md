# Sweep #18176 — TensorMC QGT, minSR & Gauge Projection (`arXiv:2612.08627`, Cycle #1504)

- **Date:** 2026-12-08
- **Paper:** *TensorMC: a Python library for tensor network calculations with Monte Carlo methods*, `arXiv:2612.08627` (`Tensor Network Variational Monte Carlo / QGT (quant-ph, cond-mat.str-el)`)
- **Contribution:** [#17004 — `contributions/2026-12-08_tensormc_qgt_minsr_gauge/NOTE.md`](../contributions/2026-12-08_tensormc_qgt_minsr_gauge/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18206` | **Lemma ID:** `LEM-2026-12-08-333316863`
- **Verification:** **CLEAN PASS** — python -W error verify_tensormc_qgt_minsr.py -> CHECKS=10/10, OVERALL: ALL PASS; lean -DwarningAsError=true TensormcQgtMinsrGauge.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `2687186eef7d3da9a52e12d9bc33a1efc1bc215d00f2e7e957b27df0d22a1333`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact rational Gaussian elimination proof that full-SR (S + eps I) X = g agrees identically with sample-space minSR O^T(O O^T + eps I)^{-1} e_tilde
Exact PEPS virtual-bond gauge null-space annihilation S*v_g = 0, g^T v_g = 0 across centered log-derivatives
Zero-regulator unregularized gauge projection (Q^T S Q) y = Q^T g achieving exact zero residual S X - g = 0 in Q
