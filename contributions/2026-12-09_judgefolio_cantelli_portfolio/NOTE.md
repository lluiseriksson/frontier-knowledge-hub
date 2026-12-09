# JudgeFolio: Weighting LLM Judges Like a Portfolio with Training Priors Across Labeling Budgets (`arXiv:2612.10937`)

- **Cycle:** `#2351` | **Contrib:** `#20087` | **Sweep:** `#22138`
- **Opportunity ID:** `OPP-2026-12-09-22168`
- **Domain:** `LLM Judge Portfolio Weighting & Cantelli Error Bounds (cs.CL, cs.LG)`
- **Python Verifier (`-W error`):** [`verify_judgefolio_cantelli_portfolio.py`](./verify_judgefolio_cantelli_portfolio.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b020d6dc95469d8633dfcff054a3167073ce17eedd5bb03f37dba67bf34dd1e7`
- **Lean 4.36.0 Module:** [`lean/JudgeFolioCantelliPortfolio.lean`](./lean/JudgeFolioCantelliPortfolio.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies JudgeFolio Cantelli Sharpe bound sig^2/(sig^2 + (mu - h)^2) <= 1, precision-weighted posterior convex enclosure, and unit-sum tangency linear tilt.

- Verified 3 exact-Q Cantelli tail, Gaussian posterior precision-blend, and tangency linear-tilt weight sum conservation certificates
- Formalized 20 Init-only Lean 4.36.0 theorems including cantelliNum_le_den, postNum_ge_min, and tiltWeight2_conserved (ALL_ZERO_BAD)
