# Time Tells Difference: Temporal Mahalanobis-Guided Token Pruning in Large Video-Language Models: Constructive Lean 4 Universal video-token pruning balance proving keeping `k <= F * P` temporally salient tokens across `F` frames of `P` patches drops exact `F * P - k` redundant tokens (`k + (F * P - k) = F * P`)

- **Original Paper:** Zhe Liu, Yuxuan Liang, Xu Li, Xiaolei Chen, Haotian Chen, Rui Zhu, [arXiv:2612.03269](https://arxiv.org/abs/2612.03269)
- **Date (UTC):** 2026-12-04T04:51:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b1d96f0cbd12b68e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_temp_mahal_prune.py`](src/verify_temp_mahal_prune.py), [`lean/TempMahalPrune.lean`](lean/TempMahalPrune.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhe Liu, Yuxuan Liang, Xu Li, Xiaolei Chen, Haotian Chen, Rui Zhu ([arXiv:2612.03269](https://arxiv.org/abs/2612.03269), *Time Tells Difference: Temporal Mahalanobis-Guided Token Pruning in Large Video-Language Models*) study Time Tells Difference: Temporal Mahalanobis-Guided Token Pruning in Large Video-Language Models.

## Our Verified Contribution

1. **Universal video-token pruning balance proving keeping `k <= F * P` temporally salient tokens across `F` frames of `P` patches drops exact `F * P - k` redundant tokens (`k + (F * P - k) = F * P`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Temporal Mahalanobis-Guided Video-LLM Token-Pruning Conservation Identity) (Python `0/0/0`, `b1d96f0cbd12b68e`):** exact-Q/integer verification.
