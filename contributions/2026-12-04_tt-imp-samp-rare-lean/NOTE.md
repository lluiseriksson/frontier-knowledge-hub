# Tensor Train Importance Sampling for Unbiased Estimation of Rare Event Probabilities for Stochastic Reaction Networks: Constructive Lean 4 Universal TT Core-Rank Savings proving bounding TT rank `rTT < dFull` across `1 <= m` reaction-network dimensions strictly cuts per-core storage `m * rTT < m * dFull` by exact savings `m * (dFull - rTT)`

- **Original Paper:** Chiheb Ben Hammouda, Maksim Chupin, Raul Tempone, [arXiv:2612.05598](https://arxiv.org/abs/2612.05598)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1f5f20bd4692314d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tt_imp_samp_rare.py`](src/verify_tt_imp_samp_rare.py), [`lean/TtImpSampRare.lean`](lean/TtImpSampRare.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chiheb Ben Hammouda, Maksim Chupin, Raul Tempone ([arXiv:2612.05598](https://arxiv.org/abs/2612.05598), *Tensor Train Importance Sampling for Unbiased Estimation of Rare Event Probabilities for Stochastic Reaction Networks*) study Tensor Train Importance Sampling for Unbiased Estimation of Rare Event Probabilities for Stochastic Reaction Networks.

## Our Verified Contribution

1. **Universal TT Core-Rank Savings proving bounding TT rank `rTT < dFull` across `1 <= m` reaction-network dimensions strictly cuts per-core storage `m * rTT < m * dFull` by exact savings `m * (dFull - rTT)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Tensor-Train Importance Sampling Rank-Compression Law) (Python `0/0/0`, `1f5f20bd4692314d`):** exact-Q/integer verification.
