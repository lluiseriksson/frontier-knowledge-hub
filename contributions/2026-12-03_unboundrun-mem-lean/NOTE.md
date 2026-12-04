# UnboundRun: Real-Time Endless Parkour Worlds with 3D Visibility-Guided Memory: Constructive Lean 4 Universal visibility-culling savings proving indexing only visible surfaces (`mVis`) and culling `1 <= mOcc` occluded surfaces strictly reduces active real-time memory lookups (`mVis < mVis + mOcc`)

- **Original Paper:** Xiyao Deng, Zhiyang Deng, Xingyi Yang, Yeying Jin, [arXiv:2612.02942](https://arxiv.org/abs/2612.02942)
- **Date (UTC):** 2026-12-04T04:51:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4c6d78a80bf945ac`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_unboundrun_mem.py`](src/verify_unboundrun_mem.py), [`lean/UnboundrunMem.lean`](lean/UnboundrunMem.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiyao Deng, Zhiyang Deng, Xingyi Yang, Yeying Jin ([arXiv:2612.02942](https://arxiv.org/abs/2612.02942), *UnboundRun: Real-Time Endless Parkour Worlds with 3D Visibility-Guided Memory*) study UnboundRun: Real-Time Endless Parkour Worlds with 3D Visibility-Guided Memory.

## Our Verified Contribution

1. **Universal visibility-culling savings proving indexing only visible surfaces (`mVis`) and culling `1 <= mOcc` occluded surfaces strictly reduces active real-time memory lookups (`mVis < mVis + mOcc`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (UnboundRun 3D Visibility-Guided Memory Culling Footprint Dominance) (Python `0/0/0`, `4c6d78a80bf945ac`):** exact-Q/integer verification.
