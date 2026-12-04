# CLOSURE-VLA: Narrow Visual States for Efficient Robot Policies: Constructive Lean 4 Universal Narrow-State VLA Compression proving cropping `tDrop >= 1` background visual tokens (`tNar + tDrop = tFull`) strictly cuts per-step visual-attention cost `tNar * tNar < tFull * tFull`

- **Original Paper:** Youwen Xu, Yunjie Tan, Rongxiang Zeng, Jing Guo, Zhijian Wu, Zhiyu Zhang, Yixian Li, [arXiv:2612.05230](https://arxiv.org/abs/2612.05230)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f35e251fb8bce676`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_closure_vla_vis.py`](src/verify_closure_vla_vis.py), [`lean/ClosureVlaVis.lean`](lean/ClosureVlaVis.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Youwen Xu, Yunjie Tan, Rongxiang Zeng, Jing Guo, Zhijian Wu, Zhiyu Zhang, Yixian Li ([arXiv:2612.05230](https://arxiv.org/abs/2612.05230), *CLOSURE-VLA: Narrow Visual States for Efficient Robot Policies*) study CLOSURE-VLA: Narrow Visual States for Efficient Robot Policies.

## Our Verified Contribution

1. **Universal Narrow-State VLA Compression proving cropping `tDrop >= 1` background visual tokens (`tNar + tDrop = tFull`) strictly cuts per-step visual-attention cost `tNar * tNar < tFull * tFull` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CLOSURE-VLA Narrow Visual-State Token-Compression Speedup Bound) (Python `0/0/0`, `f35e251fb8bce676`):** exact-Q/integer verification.
