# Uncertainty-Aware Modality Fusion for Unaligned RGB-T Salient Object Detection: Constructive Lean 4 Universal RGB-T fusion enclosure proving uncertainty-weighted mixing of RGB saliency `sLo` and thermal saliency `sHi` (`sLo <= sHi`) stays strictly enclosed in `[(w1 + w2) * sLo, (w1 + w2) * sHi]`

- **Original Paper:** Mianzhao Wang, Fan Shi, Xu Cheng, Chen Jia, Shengyong Chen, [arXiv:2612.00898](https://arxiv.org/abs/2612.00898)
- **Date (UTC):** 2026-12-04T12:05:35Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d232853177657202`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rgbt_uncert_fuse.py`](src/verify_rgbt_uncert_fuse.py), [`lean/RgbtUncertFuse.lean`](lean/RgbtUncertFuse.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mianzhao Wang, Fan Shi, Xu Cheng, Chen Jia, Shengyong Chen ([arXiv:2612.00898](https://arxiv.org/abs/2612.00898), *Uncertainty-Aware Modality Fusion for Unaligned RGB-T Salient Object Detection*) study Uncertainty-Aware Modality Fusion for Unaligned RGB-T Salient Object Detection.

## Our Verified Contribution

1. **Universal RGB-T fusion enclosure proving uncertainty-weighted mixing of RGB saliency `sLo` and thermal saliency `sHi` (`sLo <= sHi`) stays strictly enclosed in `[(w1 + w2) * sLo, (w1 + w2) * sHi]` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Unaligned RGB-T Uncertainty-Aware Convex Fusion Enclosure) (Python `0/0/0`, `d232853177657202`):** exact-Q/integer verification.
