# Comparison for degenerate Hamilton-Jacobi-Bellman equations with weighted relaxed boundary conditions (`arXiv:2612.11163`)

- **Author:** Xun Zhu (`math.AP`)
- **Sweep:** `#1895` (`OPP-2026-12-08-19932`) | **Cycle:** `#1895` | **Contrib:** `#18406`
- **Verification:**
  - Exact-Q Python (`python -W error verify_hjb_weighted_relaxed_comparison.py`)
  - Constructive Lean 4.36.0 `Init`-only (`lean/HjbWeightedRelaxedComparison.lean`, `20` theorems, `ALL_ZERO_BAD`)
