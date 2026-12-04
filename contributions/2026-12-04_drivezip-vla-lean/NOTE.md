# DriveZip: Geometry- and Semantics-Guided Visual Token Compression for Driving Vision-Language-Action Models: Constructive Lean 4 Universal Dual-Cue Driving Token Savings proving retaining `kGeo + kSem < nFull` tokens strictly reduces driving-VLA visual context length with positive discarded tokens `1 <= nFull - (kGeo + kSem)` and exact conservation

- **Original Paper:** Lin Sha, Qinghai Miao, Min Huang, Wei Ji, Chaoyang Zhao, Haiyun Guo, Jinqiao Wang, [arXiv:2612.06007](https://arxiv.org/abs/2612.06007)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9a0578a3076dc5ba`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_drivezip_vla.py`](src/verify_drivezip_vla.py), [`lean/DrivezipVla.lean`](lean/DrivezipVla.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lin Sha, Qinghai Miao, Min Huang, Wei Ji, Chaoyang Zhao, Haiyun Guo, Jinqiao Wang ([arXiv:2612.06007](https://arxiv.org/abs/2612.06007), *DriveZip: Geometry- and Semantics-Guided Visual Token Compression for Driving Vision-Language-Action Models*) study DriveZip: Geometry- and Semantics-Guided Visual Token Compression for Driving Vision-Language-Action Models.

## Our Verified Contribution

1. **Universal Dual-Cue Driving Token Savings proving retaining `kGeo + kSem < nFull` tokens strictly reduces driving-VLA visual context length with positive discarded tokens `1 <= nFull - (kGeo + kSem)` and exact conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DriveZip Geometry-plus-Semantics Visual Token Compression Bound) (Python `0/0/0`, `9a0578a3076dc5ba`):** exact-Q/integer verification.
