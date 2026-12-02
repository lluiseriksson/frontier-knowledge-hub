# Sweep #279 — Optimal Deterministic Matching of Reusable Resources: `5.92x` Rate Narrowing (`arXiv:2612.01684`)

- **Date (UTC):** 2026-12-02T08:56:01Z
- **Original author:** Pratik Chowdhury ([arXiv:2612.01684](https://arxiv.org/abs/2612.01684))
- **Contribution:** `contributions/2026-12-02_reusable-matching-urn-lp-592x-rate-narrowing-and-exact-c5-c6-thresholds` (#258)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: f61a0a9e95f2f48e`; Lean 4.36.0 `5/5`, `0 Classical.choice`, `1` axiom-free):**
  - **Author-notifiable `5.92x` narrowing of Proposition `prop:rate`:** tightens Chowdhury's $1-\frac{1}{e}-\frac{1}{ec}\le\alpha_c\le 1-\frac{1}{e}-\frac{1}{6ec}$ at both endpoints to $1-\frac{1}{e}-\frac{1}{2ec}<\alpha_c\le 1-\frac{1}{e}-\frac{e-2}{2ec}<1-\frac{1}{e}-\frac{1}{3ec}$ (`2x` tighter lower, `2.155x` tighter upper, `5.92x` narrower total sandwich) via an exact positive polynomial certificate.
  - Universal inductive Lean proof of Urn-LP primal-dual tightness for all $c\ge 1$ and arbitrary regularity $\kappa$, SOS proof of $\kappa\ge 3/4$ for two-point durations, memoryless barrier telescoping, and exact sharp $c=5$ (`(19/16)^4 < 2 < (23/20)^5`) and $c=6$ (`4651/7776 < alpha* < 70993/117649`) thresholds.
