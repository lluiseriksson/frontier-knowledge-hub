# Sweep #22138 — JudgeFolio: Weighting LLM Judges Like a Portfolio with Training Priors Across Labeling Budgets (`arXiv:2612.10937`, Cycle #2351)

- **Date:** 2026-12-09
- **Paper:** *JudgeFolio: Weighting LLM Judges Like a Portfolio with Training Priors Across Labeling Budgets*, `arXiv:2612.10937` (`LLM Judge Portfolio Weighting & Cantelli Error Bounds (cs.CL, cs.LG)`)
- **Contribution:** [#20087 — `contributions/2026-12-09_judgefolio_cantelli_portfolio/NOTE.md`](../contributions/2026-12-09_judgefolio_cantelli_portfolio/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22168` | **Verifier SHA-256:** `b020d6dc95469d8633dfcff054a3167073ce17eedd5bb03f37dba67bf34dd1e7`
- **Verification:** **CLEAN PASS** — `python -W error verify_judgefolio_cantelli_portfolio.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true JudgeFolioCantelliPortfolio.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Cantelli tail, Gaussian posterior precision-blend, and tangency linear-tilt weight sum conservation certificates
- Formalized 20 Init-only Lean 4.36.0 theorems including cantelliNum_le_den, postNum_ge_min, and tiltWeight2_conserved (ALL_ZERO_BAD)
