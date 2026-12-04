# Causality-Adjusted Data Augmentation for Domain Continual Medical Image Segmentation: Constructive Lean 4 Universal counterfactual-augmentation scaling proving pairing `N` clinical scans with `K` causality-adjusted counterfactuals per scan yields exact dataset size `N + N * K = N * (K + 1)`

- **Original Paper:** Zhanshi Zhu, Qing Dong, Gongning Luo, Wei Wang, Suyu Dong, Kuanquan Wang, [arXiv:2612.01293](https://arxiv.org/abs/2612.01293)
- **Date (UTC):** 2026-12-04T09:45:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1f064e85ea6c1c9c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_causal_aug_medseg.py`](src/verify_causal_aug_medseg.py), [`lean/CausalAugMedseg.lean`](lean/CausalAugMedseg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhanshi Zhu, Qing Dong, Gongning Luo, Wei Wang, Suyu Dong, Kuanquan Wang ([arXiv:2612.01293](https://arxiv.org/abs/2612.01293), *Causality-Adjusted Data Augmentation for Domain Continual Medical Image Segmentation*) study Causality-Adjusted Data Augmentation for Domain Continual Medical Image Segmentation.

## Our Verified Contribution

1. **Universal counterfactual-augmentation scaling proving pairing `N` clinical scans with `K` causality-adjusted counterfactuals per scan yields exact dataset size `N + N * K = N * (K + 1)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Causality-Adjusted Continual Medical-Segmentation Augmentation Factor Identity) (Python `0/0/0`, `1f064e85ea6c1c9c`):** exact-Q/integer verification.
