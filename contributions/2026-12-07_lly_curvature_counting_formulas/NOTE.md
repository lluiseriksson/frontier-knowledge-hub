# Cycle #1354 — Lin–Lu–Yau Curvature by Counting: Closed Formulas at Pairs of Vertices

- **Source:** [arXiv:2612.06772](https://arxiv.org/abs/2612.06772) (`math.CO` / `math.OC`)
- **Authors:** Víctor Mijailovic, Mircea Petrache
- **Scope:** Zero-float exact rational Wasserstein-1 optimal transport (`SPFA` min-cost flow scaled over integers) computing $\kappa_\alpha(x, y)$ and $\kappa_{\mathrm{LLY}}(x, y)$ across all pairs in $C_6, Q_3$, Petersen, $K_5$, and $K_{1,3} \square C_4$, verifying $\alpha$-constancy (`thm:constancy`), adjacent-infimum monotonicity (`prop:mono`), distance bounds, and $\kappa_{\mathrm{LLY}} = 2/5$ opposite-corner curvature, plus 20 zero-import constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact `Fraction`): [`verify_lly_curvature_counting_formulas.py`](verify_lly_curvature_counting_formulas.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`LlyCurvatureCountingFormulas.lean`](lean/LlyCurvatureCountingFormulas.lean)
