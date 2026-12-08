# Sweep #20683 — Who Bears the Markdown? (`arXiv:2612.11213`, Cycle #2231)

- **Date:** 2026-12-08
- **Paper:** *Who Bears the Markdown?*, `arXiv:2612.11213` (`Empirical Bayes Pass-Through & Markdown Econometrics (econ.GN)`)
- **Contribution:** [#18897 — `contributions/2026-12-08_markdown_empirical_bayes_shrinkage/NOTE.md`](../contributions/2026-12-08_markdown_empirical_bayes_shrinkage/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20713` | **Verifier SHA-256:** `29789e4bd45e2e5854b2d336bf657940a9631f1ab1db7b3893afd963e7b94440`
- **Verification:** **CLEAN PASS** — `python -W error verify_markdown_empirical_bayes_shrinkage.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MarkdownEmpiricalBayesShrinkage.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q shrinkage and markdown covariance regimes confirming r_j in (0, 1] and Schur variance positivity
- Formalized 20 Init-only Lean 4.36.0 theorems including schur_vAdj_id, vAdj_scaled_nonneg, and eb_mono_T (ALL_ZERO_BAD)
