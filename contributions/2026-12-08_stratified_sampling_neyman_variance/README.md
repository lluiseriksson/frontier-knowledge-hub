# Cycle #2041 — Finite-Population Stratified Sampling Variance & Neyman Optimality (`arXiv:2612.11531`)

- **Paper:** Marco Ballin, Giulio Barcaroli, *R Packages for Optimal Stratified Sampling: A Comparative Review*, [`arXiv:2612.11531`](https://arxiv.org/abs/2612.11531) (`stat.CO`, `stat.ME`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_stratified_sampling_neyman_variance.py`](./verify_stratified_sampling_neyman_variance.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/StratifiedSamplingNeymanVariance.lean`](./lean/StratifiedSamplingNeymanVariance.lean)

## Verified Core Results
1. **Stratified Design Variance & Census Zeroing (`eq:var`):** Exact rational checks on $\mathrm{Var}(\bar y_{\mathrm{st}}) = \sum_{h=1}^H \left(\frac{N_h}{N}\right)^2 \left(1 - \frac{n_h}{N_h}\right)\frac{S_h^2}{n_h}$, confirming non-negativity for $1 \le n_h \le N_h$, strict variance decrease when enlarging $n_h$, and exact zero variance in take-all strata ($n_h = N_h$).
2. **Cauchy–Schwarz Neyman Lower Bound:** Exact rational proof/check that $\left(\sum_h n_h\right) \left(\sum_h \frac{W_h^2 S_h^2}{n_h}\right) \ge \left(\sum_h W_h S_h\right)^2$, with equality achieved precisely at Neyman allocation $n_h \propto N_h S_h$.
