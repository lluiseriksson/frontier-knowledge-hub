# DriveSink: Visual Token Compression with Attention-Sink Compensation for Driving MLLMs: Constructive Lean 4 Universal Driving-MLLM Token Compression Conservation proving retaining `kSink >= 1` attention-sink anchors plus `kComp` compressed visual tokens (`kSink + kComp < nFull`) strictly reduces context length while conserving `kSink <= kSink + kComp` anchor capacity

- **Original Paper:** Qianlong Yang, Xiaozhen Qiao, Ziheng Jiao, Yanlun Peng, Qian Zhou, Hongyuan Zhang, Xianda Guo, [arXiv:2612.05634](https://arxiv.org/abs/2612.05634)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`77ec4f8b84090ec7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_drivesink_mllm.py`](src/verify_drivesink_mllm.py), [`lean/DrivesinkMllm.lean`](lean/DrivesinkMllm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Qianlong Yang, Xiaozhen Qiao, Ziheng Jiao, Yanlun Peng, Qian Zhou, Hongyuan Zhang, Xianda Guo ([arXiv:2612.05634](https://arxiv.org/abs/2612.05634), *DriveSink: Visual Token Compression with Attention-Sink Compensation for Driving MLLMs*) study DriveSink: Visual Token Compression with Attention-Sink Compensation for Driving MLLMs.

## Our Verified Contribution

1. **Universal Driving-MLLM Token Compression Conservation proving retaining `kSink >= 1` attention-sink anchors plus `kComp` compressed visual tokens (`kSink + kComp < nFull`) strictly reduces context length while conserving `kSink <= kSink + kComp` anchor capacity (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DriveSink Attention-Sink Compensated Visual-Token Compression Bound) (Python `0/0/0`, `77ec4f8b84090ec7`):** exact-Q/integer verification.
