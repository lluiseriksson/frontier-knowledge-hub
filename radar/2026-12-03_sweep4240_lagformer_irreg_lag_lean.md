# Sweep #4240 — LagFormer: Regressing Periods from Sparse, Irregularly Sampled Series: Constructive Lean 4 Universal irregular-lag identity proving consecutive inter-observation lags across any three ordered irregular timestamps (`t0 <= t1` and `t1 <= t2`) sum exactly to the outer lag (`(t2 - t1) + (t1 - t0) = t2 - t0`) (`arXiv:2612.01103`)

- **Date (UTC):** 2026-12-04T12:05:15Z
- **Original author(s):** Tejas Lohia, Matthew Graham, Andrew Drake, Ashish Mahabal ([arXiv:2612.01103](https://arxiv.org/abs/2612.01103))
- **Contribution:** `contributions/2026-12-04_lagformer-irreg-lag-lean` (#4137)
- **Verification:** Python `0/0/0` (`0b57b725a0bb99b9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal irregular-lag identity proving consecutive inter-observation lags across any three ordered irregular timestamps (`t0 <= t1` and `t1 <= t2`) sum exactly to the outer lag (`(t2 - t1) + (t1 - t0) = t2 - t0`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (LagFormer Irregular Time-Series Pairwise-Lag Telescoping Identity) (`0/0/0`):** exact arithmetic audit (`0b57b725a0bb99b9`).
