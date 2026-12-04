# Towards Compression-Aware Image Fusion: Constructive Lean 4 Universal channel-capacity conservation proving dual compressed sensor streams `b1 + b2 <= B` leave exact transmission headroom `B - (b1 + b2)` summing back to channel cap `B`

- **Original Paper:** Zhuoyuan Li, Lingyu Kong, Zhaoxiong Luo, Xinmin Feng, Hanwei Zhu, Wenrui Li, [arXiv:2612.03326](https://arxiv.org/abs/2612.03326)
- **Date (UTC):** 2026-12-04T04:51:08Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8606bfd82c4e913d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_comp_aware_fuse.py`](src/verify_comp_aware_fuse.py), [`lean/CompAwareFuse.lean`](lean/CompAwareFuse.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhuoyuan Li, Lingyu Kong, Zhaoxiong Luo, Xinmin Feng, Hanwei Zhu, Wenrui Li ([arXiv:2612.03326](https://arxiv.org/abs/2612.03326), *Towards Compression-Aware Image Fusion*) study Towards Compression-Aware Image Fusion.

## Our Verified Contribution

1. **Universal channel-capacity conservation proving dual compressed sensor streams `b1 + b2 <= B` leave exact transmission headroom `B - (b1 + b2)` summing back to channel cap `B` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Compression-Aware Remote Image Fusion Dual-Stream Bitrate-Cap Margin) (Python `0/0/0`, `8606bfd82c4e913d`):** exact-Q/integer verification.
