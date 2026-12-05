# S$^2$Mem: From Sparse Cues to Decision-Relevant Memory in Vision-Language-Action Models: Constructive Lean 4 Universal Sparse-Cue Memory Savings proving retaining `kCue < nHist` decision-relevant cues per step across `T >= 1` VLA episodes strictly compresses memory `T * kCue < T * nHist` by exact `T * (nHist - kCue)`

- **Original Paper:** Jiahang Bai, Leyang Wang, Zixuan Huang, Wenxuan Guo, Xutao Sun, Kaixi Ying, Xiaowen Qin, Ze Chen, Erjin Zhou, Yixing Gao, [arXiv:2612.06133](https://arxiv.org/abs/2612.06133)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ac485e1accb36691`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_s2mem_vla_cue.py`](src/verify_s2mem_vla_cue.py), [`lean/S2memVlaCue.lean`](lean/S2memVlaCue.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiahang Bai, Leyang Wang, Zixuan Huang, Wenxuan Guo, Xutao Sun, Kaixi Ying, Xiaowen Qin, Ze Chen, Erjin Zhou, Yixing Gao ([arXiv:2612.06133](https://arxiv.org/abs/2612.06133), *S$^2$Mem: From Sparse Cues to Decision-Relevant Memory in Vision-Language-Action Models*) study S$^2$Mem: From Sparse Cues to Decision-Relevant Memory in Vision-Language-Action Models.

## Our Verified Contribution

1. **Universal Sparse-Cue Memory Savings proving retaining `kCue < nHist` decision-relevant cues per step across `T >= 1` VLA episodes strictly compresses memory `T * kCue < T * nHist` by exact `T * (nHist - kCue)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (S2Mem Sparse Decision-Relevant VLA Memory Compression Bound) (Python `0/0/0`, `ac485e1accb36691`):** exact-Q/integer verification.
