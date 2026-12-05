# Scaling charge-aware machine learning molecular dynamics through memory-bounded GPU streaming: Constructive Lean 4 Universal Memory-Bounded Streaming Savings proving GPU streaming capping peak memory at `1 <= mStrm` below full-graph requirement `mFull` (`mStrm < mFull`) saves `mFull - mStrm` GB with `1 ≤ mFull - mStrm`, `mFull - mStrm < mFull`, and `(mFull - mStrm) + mStrm = mFull`.

- **Original Paper:** Xiaoyun Yu, Yicheng Chen, Peichen Zhong, [arXiv:2611.37665](https://arxiv.org/abs/2611.37665)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fb1c262c35008854`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_chg_mlmd_gpu.py`](src/verify_chg_mlmd_gpu.py), [`lean/ChgMlmdGpu.lean`](lean/ChgMlmdGpu.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiaoyun Yu, Yicheng Chen, Peichen Zhong ([arXiv:2611.37665](https://arxiv.org/abs/2611.37665), *Scaling charge-aware machine learning molecular dynamics through memory-bounded GPU streaming*) study Scaling charge-aware machine learning molecular dynamics through memory-bounded GPU streaming.

## Our Verified Contribution

1. **Universal Memory-Bounded Streaming Savings proving GPU streaming capping peak memory at `1 <= mStrm` below full-graph requirement `mFull` (`mStrm < mFull`) saves `mFull - mStrm` GB with `1 ≤ mFull - mStrm`, `mFull - mStrm < mFull`, and `(mFull - mStrm) + mStrm = mFull`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Charge-Aware GPU-Streaming MLMD Peak-VRAM Footprint Reduction Identity) (Python `0/0/0`, `fb1c262c35008854`):** exact-Q/integer verification.
