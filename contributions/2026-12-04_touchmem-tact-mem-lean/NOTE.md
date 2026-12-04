# TouchMem: Improving Embodied Coding Agents with Tactile Memory: Constructive Lean 4 Universal tactile-memory augmentation proving appending `1 <= mTact` force/contact episodes to `mVis` visual memory episodes strictly expands embodied context (`mVis < mVis + mTact` and `(mVis + mTact) - mVis = mTact`)

- **Original Paper:** Jizhong Li, Mufan Shi, Nan Min, DaLi Zhou, Shunlin Lu, Ziyi Ye, [arXiv:2612.01109](https://arxiv.org/abs/2612.01109)
- **Date (UTC):** 2026-12-04T12:05:14Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b298c205c9b8ce47`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_touchmem_tact_mem.py`](src/verify_touchmem_tact_mem.py), [`lean/TouchmemTactMem.lean`](lean/TouchmemTactMem.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jizhong Li, Mufan Shi, Nan Min, DaLi Zhou, Shunlin Lu, Ziyi Ye ([arXiv:2612.01109](https://arxiv.org/abs/2612.01109), *TouchMem: Improving Embodied Coding Agents with Tactile Memory*) study TouchMem: Improving Embodied Coding Agents with Tactile Memory.

## Our Verified Contribution

1. **Universal tactile-memory augmentation proving appending `1 <= mTact` force/contact episodes to `mVis` visual memory episodes strictly expands embodied context (`mVis < mVis + mTact` and `(mVis + mTact) - mVis = mTact`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (TouchMem Tactile-Memory Multimodal Context Expansion) (Python `0/0/0`, `b298c205c9b8ce47`):** exact-Q/integer verification.
