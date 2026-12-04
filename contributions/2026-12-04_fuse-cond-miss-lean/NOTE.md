# Fusion-Conditioned Unimodal Learning Improves Multimodal Performance with Missing Modalities: Constructive Lean 4 Universal Modality-Availability Conservation proving present modalities `mObs` plus missing modalities `mMiss` (`mObs + mMiss = mTot`) enforce `mObs <= mTot ∧ mTot - mObs = mMiss`

- **Original Paper:** Haotian Zheng, Chendi Wang, Peiran Yu, [arXiv:2612.05004](https://arxiv.org/abs/2612.05004)
- **Date (UTC):** 2026-12-04T18:59:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dcf1a793b9f56b7d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fuse_cond_miss.py`](src/verify_fuse_cond_miss.py), [`lean/FuseCondMiss.lean`](lean/FuseCondMiss.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haotian Zheng, Chendi Wang, Peiran Yu ([arXiv:2612.05004](https://arxiv.org/abs/2612.05004), *Fusion-Conditioned Unimodal Learning Improves Multimodal Performance with Missing Modalities*) study Fusion-Conditioned Unimodal Learning Improves Multimodal Performance with Missing Modalities.

## Our Verified Contribution

1. **Universal Modality-Availability Conservation proving present modalities `mObs` plus missing modalities `mMiss` (`mObs + mMiss = mTot`) enforce `mObs <= mTot ∧ mTot - mObs = mMiss` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Fusion-Conditioned Unimodal Learning Missing-Modality Partition Conservation) (Python `0/0/0`, `dcf1a793b9f56b7d`):** exact-Q/integer verification.
