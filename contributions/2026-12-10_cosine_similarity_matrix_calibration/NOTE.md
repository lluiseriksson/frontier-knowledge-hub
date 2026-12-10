# Near-Optimal Cosine Similarity Matrix Calibration (`arXiv:2612.09837`)

- **Cycle:** `#2817` | **Contrib:** `#23207` | **Sweep:** `#25718`
- **Opportunity ID:** `OPP-2026-12-10-25623`
- **Domain:** `Statistical Machine Learning & Matrix Calibration, Elliptope Projection (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_cosine_calibration.py`](./verify_cosine_calibration.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c68cdf33074ad131488cc3f0e2ea7ec457be635a81e8b646175683bb7b3e7454`
- **Lean 4.36.0 Module:** [`lean/CosineMatrixCalibration.lean`](./lean/CosineMatrixCalibration.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies erasure energy variance Var(h) <= q(1-q)B (3/50 vs 2022/15625 < 96/625), ratio identity & minimax gaps (144, r=9/25), and elliptope Pythagorean surplus 1/3.

- Verified 3 exact-Q suites covering random-mask energy variance coherence bounds, off-diagonal shrinkage ratio identity/minimax gaps, and elliptope Pythagorean surplus
- Formalized 20 Init-only Lean 4.36.0 theorems including pythagorean_surplus_identity, pythagorean_projection_shrinks, and coherence_fourth_power_bound (ALL_ZERO_BAD)
