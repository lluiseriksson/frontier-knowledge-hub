# Measuring Change in Income Inequality: An Axiomatic Approach (`arXiv:2612.11318`)

- **Cycle:** `#1869` | **Contrib:** `#18380` | **Domain:** `econ.GN` (Axiomatic Social Choice & Inequality Measurement)
- **Paper:** *Measuring Change in Income Inequality: An Axiomatic Approach with Applications to Europe and US*, `arXiv:2612.11318`
- **Python Verifier:** [`verify_axiomatic_inequality_change_ratio.py`](./verify_axiomatic_inequality_change_ratio.py) (`python -W error`, exact rational arithmetic)
- **Lean 4.36.0 Module:** [`lean/AxiomaticInequalityChangeRatio.lean`](./lean/AxiomaticInequalityChangeRatio.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **Axiomatic Ratio Representation (`Prop. ratio`, `Prop. unique`):** An inequality-change index satisfies axioms (A1)--(A5) iff $I(x, y) = \theta(y)/\theta(x)$ for a scale- and replication-invariant function $\theta(x) \ge 1$ (attaining $\theta(x) = 1$ iff $x$ has equal incomes) strictly decreasing under progressive Pigou--Dalton transfers.
2. **Pigou--Dalton Transfer Reduction & Cocycle Consistency:** Exact verification of $I(x, y) I(y, z) = I(x, z)$, scale invariance $\theta(\lambda x) = \theta(x)$, $k$-fold population replication invariance, and strict variance/Theil reduction under mean-preserving spreads.
3. **Subgroup Generalized-Entropy Decomposition Weights (`Prop. decomp`):** Factor weights $w_g = p_g (\mu_g / \mu)^\alpha$ reduce identically to population shares ($\sum_g p_g = 1$ at $\alpha = 0$) and income shares ($\sum_g p_g \mu_g / \mu = 1$ at $\alpha = 1$).
