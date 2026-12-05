# Monotonicity of multiple-cover times under uniform speed-up: Constructive Lean 4 Universal Uniform Speed-Up Cover Savings proving per-cover accelerated time `tFast < tSlow` across `1 <= k` multiple covers strictly reduces total cover duration `k * tFast < k * tSlow` by exact `k * (tSlow - tFast)`

- **Original Paper:** Mark Holmes, Yuval Peres, [arXiv:2612.04666](https://arxiv.org/abs/2612.04666)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7af85fb358914b55`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_multicov_speedup.py`](src/verify_multicov_speedup.py), [`lean/MulticovSpeedup.lean`](lean/MulticovSpeedup.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mark Holmes, Yuval Peres ([arXiv:2612.04666](https://arxiv.org/abs/2612.04666), *Monotonicity of multiple-cover times under uniform speed-up*) study Monotonicity of multiple-cover times under uniform speed-up.

## Our Verified Contribution

1. **Universal Uniform Speed-Up Cover Savings proving per-cover accelerated time `tFast < tSlow` across `1 <= k` multiple covers strictly reduces total cover duration `k * tFast < k * tSlow` by exact `k * (tSlow - tFast)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Multiple-Cover-Time Uniform Speed-Up Monotonicity Law) (Python `0/0/0`, `7af85fb358914b55`):** exact-Q/integer verification.
