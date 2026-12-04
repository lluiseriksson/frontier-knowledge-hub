# Lost After the First Sentence: How Fine-Tuning Stores Facts: Constructive Lean 4 Universal positional-storage gap proving whenever later-sentence fact recall falls strictly below first-sentence recall (`rLat < rFir`), positional drop `rFir - rLat` is strictly positive (`1 <= rFir - rLat` and `rLat + (rFir - rLat) = rFir`)

- **Original Paper:** Zhiyun Shi, ChiChih Hsieh, Yuxuan Chen, ChengXi Song, Qingzhi Zeng, [arXiv:2612.00901](https://arxiv.org/abs/2612.00901)
- **Date (UTC):** 2026-12-04T12:05:35Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d8a469d1476f7c7e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sft_first_sent_bias.py`](src/verify_sft_first_sent_bias.py), [`lean/SftFirstSentBias.lean`](lean/SftFirstSentBias.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhiyun Shi, ChiChih Hsieh, Yuxuan Chen, ChengXi Song, Qingzhi Zeng ([arXiv:2612.00901](https://arxiv.org/abs/2612.00901), *Lost After the First Sentence: How Fine-Tuning Stores Facts*) study Lost After the First Sentence: How Fine-Tuning Stores Facts.

## Our Verified Contribution

1. **Universal positional-storage gap proving whenever later-sentence fact recall falls strictly below first-sentence recall (`rLat < rFir`), positional drop `rFir - rLat` is strictly positive (`1 <= rFir - rLat` and `rLat + (rFir - rLat) = rFir`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Fine-Tuning First-Sentence Positional Fact-Storage Decay Gap) (Python `0/0/0`, `d8a469d1476f7c7e`):** exact-Q/integer verification.
