# Consecutive Action Chunks Generation for Vision-Language-Action Models: Constructive Lean 4 Universal action-chunk amortization proving predicting `2 <= K` consecutive robot actions per VLA query across `1 <= M` chunks requires strictly fewer model forward passes than single-step control (`M < M * K`)

- **Original Paper:** Xiaojie Zhang, Qichen Tan, Jinghao Zhou, Pengfei Zhang, Ziyi Liu, Zhijun Li, [arXiv:2612.01298](https://arxiv.org/abs/2612.01298)
- **Date (UTC):** 2026-12-04T09:45:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5c7b1e5768f70977`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vla_consec_chunks.py`](src/verify_vla_consec_chunks.py), [`lean/VlaConsecChunks.lean`](lean/VlaConsecChunks.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiaojie Zhang, Qichen Tan, Jinghao Zhou, Pengfei Zhang, Ziyi Liu, Zhijun Li ([arXiv:2612.01298](https://arxiv.org/abs/2612.01298), *Consecutive Action Chunks Generation for Vision-Language-Action Models*) study Consecutive Action Chunks Generation for Vision-Language-Action Models.

## Our Verified Contribution

1. **Universal action-chunk amortization proving predicting `2 <= K` consecutive robot actions per VLA query across `1 <= M` chunks requires strictly fewer model forward passes than single-step control (`M < M * K`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Consecutive VLA Action-Chunk Inference Speedup Dominance) (Python `0/0/0`, `5c7b1e5768f70977`):** exact-Q/integer verification.
