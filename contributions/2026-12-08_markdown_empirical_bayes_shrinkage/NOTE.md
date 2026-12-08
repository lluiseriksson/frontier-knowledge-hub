# Who Bears the Markdown? (`arXiv:2612.11213`)

- **Cycle:** `#2231` | **Contrib:** `#18897` | **Sweep:** `#20683`
- **Opportunity ID:** `OPP-2026-12-08-20713`
- **Domain:** `Empirical Bayes Pass-Through & Markdown Econometrics (econ.GN)`
- **Python Verifier (`-W error`):** [`verify_markdown_empirical_bayes_shrinkage.py`](./verify_markdown_empirical_bayes_shrinkage.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=29789e4bd45e2e5854b2d336bf657940a9631f1ab1db7b3893afd963e7b94440`
- **Lean 4.36.0 Module:** [`lean/MarkdownEmpiricalBayesShrinkage.lean`](./lean/MarkdownEmpiricalBayesShrinkage.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies empirical-Bayes shrinkage monotonicity in T_j and Schur-complement variance positivity v_t V_adj = (v_t a + c)^2 + (v_t V - c^2) >= 0.

- Verified 3 exact-Q shrinkage and markdown covariance regimes confirming r_j in (0, 1] and Schur variance positivity
- Formalized 20 Init-only Lean 4.36.0 theorems including schur_vAdj_id, vAdj_scaled_nonneg, and eb_mono_T (ALL_ZERO_BAD)
