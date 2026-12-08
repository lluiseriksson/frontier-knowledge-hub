# Cycle #2067 — EgoIDK Youden Abstention Separation & HM-AM Enclosures (`arXiv:2612.11598`)

- **Paper:** Davide Berasi, Luca Zanella, Yongqin Xian, Alessio Tonioni, Elisa Ricci, Massimiliano Mancini, *EgoIDK: Benchmarking Abstention under Missing Visual Evidence in Egocentric Videos*, [`arXiv:2612.11598`](https://arxiv.org/abs/2612.11598) (`cs.CV`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_egoidk_abstention_harmonic_bounds.py`](./verify_egoidk_abstention_harmonic_bounds.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/EgoidkAbstentionHarmonicBounds.lean`](./lean/EgoidkAbstentionHarmonicBounds.lean)

## Verified Core Results
1. **Youden Abstention Separation & Coverage (`sec:eval_metrics`):** Exact rational checks on `Delta = Abst_U - Abst_A in [-1, 1]` and `Cov_A = 1 - Abst_A in [0, 1]`, verifying `Delta = 0` for any constant-rate policy and `Delta = 1` uniquely at `(Abst_U, Abst_A) = (1, 0)`.
2. **Harmonic Mean Overall Score vs Arithmetic Mean (`sec:eval_metrics`):** Exact proof that `HM = 2 Acc_A Abst_U / (Acc_A + Abst_U) <= (Acc_A + Abst_U) / 2` and `HM = 0` whenever either `Acc_A = 0` or `Abst_U = 0` (preventing always-abstain inflation).
