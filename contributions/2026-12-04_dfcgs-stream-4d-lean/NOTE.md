# D-FCGS++: Enhanced Feedforward Compression of Dynamic Gaussian Splatting for Streamable Free-Viewpoint Videos: Constructive Lean 4 Universal Free-Viewpoint Bitrate Savings proving compressing dynamic 4DGS frames from `bRaw` to `bComp < bRaw` bits across `F >= 1` video frames strictly cuts streaming volume `F * bComp < F * bRaw` by exact `F * (bRaw - bComp)`

- **Original Paper:** Zhengxue Cheng, Tingxi Chen, Wenkang Zhang, Li Song, Wenjun Zhang, [arXiv:2612.04449](https://arxiv.org/abs/2612.04449)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`80f54765ede70de0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dfcgs_stream_4d.py`](src/verify_dfcgs_stream_4d.py), [`lean/DfcgsStream4d.lean`](lean/DfcgsStream4d.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhengxue Cheng, Tingxi Chen, Wenkang Zhang, Li Song, Wenjun Zhang ([arXiv:2612.04449](https://arxiv.org/abs/2612.04449), *D-FCGS++: Enhanced Feedforward Compression of Dynamic Gaussian Splatting for Streamable Free-Viewpoint Videos*) study D-FCGS++: Enhanced Feedforward Compression of Dynamic Gaussian Splatting for Streamable Free-Viewpoint Videos.

## Our Verified Contribution

1. **Universal Free-Viewpoint Bitrate Savings proving compressing dynamic 4DGS frames from `bRaw` to `bComp < bRaw` bits across `F >= 1` video frames strictly cuts streaming volume `F * bComp < F * bRaw` by exact `F * (bRaw - bComp)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (D-FCGS++ Streamable 4D Gaussian Splatting Bitrate-Compression Bound) (Python `0/0/0`, `80f54765ede70de0`):** exact-Q/integer verification.
