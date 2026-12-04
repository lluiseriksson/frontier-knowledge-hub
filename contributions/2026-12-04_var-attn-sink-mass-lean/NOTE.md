# Anchored and Aging: A Deep Dive into What Attention Sinks Do in Next-Scale Visual Autoregression: Constructive Lean 4 Universal attention-mass conservation proving whenever anchor sink tokens absorb `mSink <= M` of total scaled attention weight `M`, residual spatial-content attention equals `M - mSink` with `mSink + (M - mSink) = M`

- **Original Paper:** Ziyang Wang, Chenxu Yao, Yu Tian, Qixi Lu, Lei Huang, Xinyi Zeng, [arXiv:2612.01437](https://arxiv.org/abs/2612.01437)
- **Date (UTC):** 2026-12-04T09:45:16Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3f46e0eb80282fa5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_var_attn_sink_mass.py`](src/verify_var_attn_sink_mass.py), [`lean/VarAttnSinkMass.lean`](lean/VarAttnSinkMass.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ziyang Wang, Chenxu Yao, Yu Tian, Qixi Lu, Lei Huang, Xinyi Zeng ([arXiv:2612.01437](https://arxiv.org/abs/2612.01437), *Anchored and Aging: A Deep Dive into What Attention Sinks Do in Next-Scale Visual Autoregression*) study Anchored and Aging: A Deep Dive into What Attention Sinks Do in Next-Scale Visual Autoregression.

## Our Verified Contribution

1. **Universal attention-mass conservation proving whenever anchor sink tokens absorb `mSink <= M` of total scaled attention weight `M`, residual spatial-content attention equals `M - mSink` with `mSink + (M - mSink) = M` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Next-Scale VAR Attention-Sink Probability-Mass Partition) (Python `0/0/0`, `3f46e0eb80282fa5`):** exact-Q/integer verification.
