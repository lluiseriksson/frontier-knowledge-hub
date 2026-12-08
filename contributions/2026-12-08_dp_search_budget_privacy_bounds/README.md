# Cycle #2129 — Differentially Private Synthetic Search Privacy & Budget Composition (`arXiv:2612.11466`)

- **Paper:** Anamika Lochab, Sheshera Mysore, Maks Cegielski-Johnson, Sydney Graham, Ruqi Zhang, Zinan Lin, Sihao Chen, Longqi Yang, *Syntheto: Optimizing the Utility of Differentially Private Synthetic Text with Pipeline Search*, [`arXiv:2612.11466`](https://arxiv.org/abs/2612.11466) (`cs.CR`, `cs.CL`, `cs.LG`, `stat.ML`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_dp_search_budget_privacy_bounds.py`](./verify_dp_search_budget_privacy_bounds.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/DpSearchBudgetPrivacyBounds.lean`](./lean/DpSearchBudgetPrivacyBounds.lean)

## Verified Core Results
1. **Truncated Geometric/NegBinom Search Expectancy (`privacy_of_search.tex`):** Exact rational checks on expected steps $m = \mathbb{E}[K] = \frac{\eta (1 - \gamma)}{\gamma(1 - \gamma^\eta)}$ vs truncated discrete distribution $\sum_{k=1}^\eta k \Pr(K = k)$ cleanly in $\mathbb{Q}$.
2. **Failure Parameter & Proposal Ratio Bounds (`eq:app-proposal-bounds`, `eq:app-search`):** Exact check on $\delta = m C \delta_c$, additive search privacy loss, and ratio containment $c \pi_0(r) \le \pi_j(r \mid h_j) \le C \pi_0(r)$.
