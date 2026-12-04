# LagFormer: Regressing Periods from Sparse, Irregularly Sampled Series: Constructive Lean 4 Universal irregular-lag identity proving consecutive inter-observation lags across any three ordered irregular timestamps (`t0 <= t1` and `t1 <= t2`) sum exactly to the outer lag (`(t2 - t1) + (t1 - t0) = t2 - t0`)

- **Original Paper:** Tejas Lohia, Matthew Graham, Andrew Drake, Ashish Mahabal, [arXiv:2612.01103](https://arxiv.org/abs/2612.01103)
- **Date (UTC):** 2026-12-04T12:05:15Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0b57b725a0bb99b9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lagformer_irreg_lag.py`](src/verify_lagformer_irreg_lag.py), [`lean/LagformerIrregLag.lean`](lean/LagformerIrregLag.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tejas Lohia, Matthew Graham, Andrew Drake, Ashish Mahabal ([arXiv:2612.01103](https://arxiv.org/abs/2612.01103), *LagFormer: Regressing Periods from Sparse, Irregularly Sampled Series*) study LagFormer: Regressing Periods from Sparse, Irregularly Sampled Series.

## Our Verified Contribution

1. **Universal irregular-lag identity proving consecutive inter-observation lags across any three ordered irregular timestamps (`t0 <= t1` and `t1 <= t2`) sum exactly to the outer lag (`(t2 - t1) + (t1 - t0) = t2 - t0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LagFormer Irregular Time-Series Pairwise-Lag Telescoping Identity) (Python `0/0/0`, `0b57b725a0bb99b9`):** exact-Q/integer verification.
