# Sweep #20021 — Near-Optimal Streaming Submodular Maximization over Matroids (`arXiv:2612.11684`, Cycle #2014)

- **Date:** 2026-12-08
- **Paper:** *Near-Optimal Streaming Submodular Maximization over Matroids*, `arXiv:2612.11684` (`Streaming Algorithms & Submodular Optimization (cs.DS)`)
- **Contribution:** [#18525 — `contributions/2026-12-08_submodular_matroid_coverage_majorant/NOTE.md`](../contributions/2026-12-08_submodular_matroid_coverage_majorant/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20051` | **Verifier SHA-256:** `b26811c21c80b3d858ec590d6485da5d3643855cfde74262c17b3811dea89ff4`
- **Verification:** **CLEAN PASS** — `python -W error verify_submodular_matroid_coverage_majorant.py` -> `CHECKS=271`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SubmodularMatroidCoverageMajorant.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 271 exact rational coverage majorant inequalities, likelihood-ratio expectations, and matroid basis exchange checks
- Formalized 20 Init-only Lean 4.36.0 theorems including entropyMajorantLine_at_one, diminishing_returns_diff, and matroid_exchange_gap (ALL_ZERO_BAD)
