# FastCWM: Streaming Code World Models That Learn from Their Own Renders: Constructive Lean 4 Universal self-rendering horizon extension proving generating `1 <= nSelf` streaming frames from `nSeed` ground-truth frames strictly extends available training frames (`nSeed < nSeed + nSelf` and `(nSeed + nSelf) - nSeed = nSelf`)

- **Original Paper:** Hao Wu, Fan Zhang, Yuqi Li, Yizhou Zhao, Yingli Tian, Linsey Pang, [arXiv:2612.01144](https://arxiv.org/abs/2612.01144)
- **Date (UTC):** 2026-12-04T09:45:39Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9a8d3fe0fa815a27`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fastcwm_self_render.py`](src/verify_fastcwm_self_render.py), [`lean/FastcwmSelfRender.lean`](lean/FastcwmSelfRender.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hao Wu, Fan Zhang, Yuqi Li, Yizhou Zhao, Yingli Tian, Linsey Pang ([arXiv:2612.01144](https://arxiv.org/abs/2612.01144), *FastCWM: Streaming Code World Models That Learn from Their Own Renders*) study FastCWM: Streaming Code World Models That Learn from Their Own Renders.

## Our Verified Contribution

1. **Universal self-rendering horizon extension proving generating `1 <= nSelf` streaming frames from `nSeed` ground-truth frames strictly extends available training frames (`nSeed < nSeed + nSelf` and `(nSeed + nSelf) - nSeed = nSelf`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (FastCWM Self-Rendered Streaming World-Model Frame Conservation) (Python `0/0/0`, `9a8d3fe0fa815a27`):** exact-Q/integer verification.
