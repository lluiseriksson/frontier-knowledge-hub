# Cycle #2027 — Neural Postselection Log-Odds Gap & Hidden-Syndrome Jensen Bound (`arXiv:2612.11713`)

- **Paper:** Hongkun Chen, Grace M. Sommers, J. Wilson Staples, Yifan F. Zhang, *Online Neural Postselection of Fault-Tolerant Quantum Resources*, [`arXiv:2612.11713`](https://arxiv.org/abs/2612.11713) (`quant-ph`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_neural_postselection_ftqc_bounds.py`](./verify_neural_postselection_ftqc_bounds.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/NeuralPostselectionFtqcBounds.lean`](./lean/NeuralPostselectionFtqcBounds.lean)

## Verified Core Results
1. **Posterior Log-Odds Gap & Bayes Thresholding (`eq:full-gap`, `eq:training-label`):** Exact rational checks on success vs. failure posterior odds $\frac{P(L=\hat\ell \mid S)}{P(L\ne \hat\ell \mid S)} = \frac{p}{1-p} > 1 \iff p > \frac{1}{2}$ across fault-tolerant visible syndrome trajectories.
2. **Marginalized Hidden-Syndrome Jensen Upper Bound:** Exact rational verification that for any hidden syndrome distribution $P(S_{\mathrm{hid}} \mid S_{\mathrm{vis}})$,
   $$\max_\ell \sum_{S_{\mathrm{hid}}} P(S_{\mathrm{hid}}\mid S_{\mathrm{vis}}) P(L=\ell\mid S) \le \sum_{S_{\mathrm{hid}}} P(S_{\mathrm{hid}}\mid S_{\mathrm{vis}}) \max_\ell P(L=\ell\mid S),$$
   proving optimal decoder accuracy improves monotonically with additional syndrome visibility.
