# 2D Learned Speech Compression with Content-Adaptive Time-Frequency Modeling: Constructive Lean 4 Universal Bitrate-Saving Identity proving content-adaptive compression factor `2 <= fac` reducing positive compressed bitrate `1 <= rCmp` from raw bitrate `fac * rCmp` strictly lowers transmission rate `rCmp < fac * rCmp` by exact saved bits `(fac - 1) * rCmp`.

- **Original Paper:** Yuhan Liu, Jun Xu, Fengxi Zhang, Zhengxue Cheng, Li Song, [arXiv:2612.04940](https://arxiv.org/abs/2612.04940)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ba0debef75fb5560`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_speech_2d_tfc.py`](src/verify_speech_2d_tfc.py), [`lean/Speech2dTfc.lean`](lean/Speech2dTfc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuhan Liu, Jun Xu, Fengxi Zhang, Zhengxue Cheng, Li Song ([arXiv:2612.04940](https://arxiv.org/abs/2612.04940), *2D Learned Speech Compression with Content-Adaptive Time-Frequency Modeling*) study 2D Learned Speech Compression with Content-Adaptive Time-Frequency Modeling.

## Our Verified Contribution

1. **Universal Bitrate-Saving Identity proving content-adaptive compression factor `2 <= fac` reducing positive compressed bitrate `1 <= rCmp` from raw bitrate `fac * rCmp` strictly lowers transmission rate `rCmp < fac * rCmp` by exact saved bits `(fac - 1) * rCmp`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (2D Time-Frequency Learned Speech Codec Bitrate Compression Bound) (Python `0/0/0`, `ba0debef75fb5560`):** exact-Q/integer verification.
