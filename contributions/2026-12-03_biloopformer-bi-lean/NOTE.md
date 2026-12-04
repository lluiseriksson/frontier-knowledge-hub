# BiLoopFormer: Reusing a Shared Transformer Stack Forward and Backward for Vision: Constructive Lean 4 Universal weight-sharing depth identity proving traversing a shared `L`-layer transformer stack forward and backward achieves `2 * L` effective depth while saving `L` unique layer weights (`L + L = 2 * L` and `L < 2 * L` for `1 <= L`)

- **Original Paper:** Zhuoran Zheng, [arXiv:2612.03102](https://arxiv.org/abs/2612.03102)
- **Date (UTC):** 2026-12-04T04:51:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`eabfa9adce2f9624`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_biloopformer_bi.py`](src/verify_biloopformer_bi.py), [`lean/BiloopformerBi.lean`](lean/BiloopformerBi.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhuoran Zheng ([arXiv:2612.03102](https://arxiv.org/abs/2612.03102), *BiLoopFormer: Reusing a Shared Transformer Stack Forward and Backward for Vision*) study BiLoopFormer: Reusing a Shared Transformer Stack Forward and Backward for Vision.

## Our Verified Contribution

1. **Universal weight-sharing depth identity proving traversing a shared `L`-layer transformer stack forward and backward achieves `2 * L` effective depth while saving `L` unique layer weights (`L + L = 2 * L` and `L < 2 * L` for `1 <= L`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (BiLoopFormer Bidirectional Shared-Stack Effective Depth Doubling) (Python `0/0/0`, `eabfa9adce2f9624`):** exact-Q/integer verification.
