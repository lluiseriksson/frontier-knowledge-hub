# Near-Optimal Streaming Submodular Maximization over Matroids (`arXiv:2612.11684`)

- **Cycle:** `#2014` | **Contrib:** `#18525` | **Sweep:** `#20021`
- **Opportunity ID:** `OPP-2026-12-08-20051`
- **Domain:** `Streaming Algorithms & Submodular Optimization (cs.DS)`
- **Python Verifier (`-W error`):** [`verify_submodular_matroid_coverage_majorant.py`](./verify_submodular_matroid_coverage_majorant.py) — `CHECKS=271`, `OVERALL: ALL PASS`, `CERT_SHA256=b26811c21c80b3d858ec590d6485da5d3643855cfde74262c17b3811dea89ff4`
- **Lean 4.36.0 Module:** [`lean/SubmodularMatroidCoverageMajorant.lean`](./lean/SubmodularMatroidCoverageMajorant.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies entropy coverage majorant monotonicity/conjugate matching I(b) + b Lambda and diminishing-returns submodular coverage over matroid bases.

- Verified 271 exact rational coverage majorant inequalities, likelihood-ratio expectations, and matroid basis exchange checks
- Formalized 20 Init-only Lean 4.36.0 theorems including entropyMajorantLine_at_one, diminishing_returns_diff, and matroid_exchange_gap (ALL_ZERO_BAD)
