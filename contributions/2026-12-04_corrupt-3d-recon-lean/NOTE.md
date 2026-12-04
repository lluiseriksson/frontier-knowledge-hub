# Benchmarking Corruption Robustness for Feed-forward 3D Reconstruction Models: Constructive Lean 4 Universal corruption-sensitivity identity proving corrupted-input 3D Chamfer error strictly above clean error (`eClean < eCorr`) certifies positive degradation penalty (`1 <= eCorr - eClean`) and exact additive recovery

- **Original Paper:** Zhiheng Zhang, Dongliang Xu, Xiangtao Kong, Shengliang Liu, Tianyu Wang, Yue Yao, [arXiv:2612.02105](https://arxiv.org/abs/2612.02105)
- **Date (UTC):** 2026-12-04T09:44:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7ef8493cf9d6cbb2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_corrupt_3d_recon.py`](src/verify_corrupt_3d_recon.py), [`lean/Corrupt3dRecon.lean`](lean/Corrupt3dRecon.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhiheng Zhang, Dongliang Xu, Xiangtao Kong, Shengliang Liu, Tianyu Wang, Yue Yao ([arXiv:2612.02105](https://arxiv.org/abs/2612.02105), *Benchmarking Corruption Robustness for Feed-forward 3D Reconstruction Models*) study Benchmarking Corruption Robustness for Feed-forward 3D Reconstruction Models.

## Our Verified Contribution

1. **Universal corruption-sensitivity identity proving corrupted-input 3D Chamfer error strictly above clean error (`eClean < eCorr`) certifies positive degradation penalty (`1 <= eCorr - eClean`) and exact additive recovery (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Feed-Forward 3D-Reconstruction Corruption-Degradation Gap Witness) (Python `0/0/0`, `7ef8493cf9d6cbb2`):** exact-Q/integer verification.
