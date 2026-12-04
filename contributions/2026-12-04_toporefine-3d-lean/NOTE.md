# TopoRefine: Geometry-Guided Topology Refinement for Native 3D Generation: Constructive Lean 4 Universal Stellar Triangle-Split Euler Invariance proving refining `k` triangular faces (`V' = V + k`, `E' = E + 3*k`, `F' = F + 2*k`) preserves exact Euler characteristic `(V + k) - (E + 3*k) + (F + 2*k) = V - E + F`

- **Original Paper:** Dongfang Sun, Xianze Fang, Jingnan Gao, Qiyuan Feng, Jiayin Zhu, Yunuo Chen, Jiangjing Lyu, Yichao Yan, [arXiv:2612.05606](https://arxiv.org/abs/2612.05606)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`773310cd407ca6be`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_toporefine_3d.py`](src/verify_toporefine_3d.py), [`lean/Toporefine3d.lean`](lean/Toporefine3d.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dongfang Sun, Xianze Fang, Jingnan Gao, Qiyuan Feng, Jiayin Zhu, Yunuo Chen, Jiangjing Lyu, Yichao Yan ([arXiv:2612.05606](https://arxiv.org/abs/2612.05606), *TopoRefine: Geometry-Guided Topology Refinement for Native 3D Generation*) study TopoRefine: Geometry-Guided Topology Refinement for Native 3D Generation.

## Our Verified Contribution

1. **Universal Stellar Triangle-Split Euler Invariance proving refining `k` triangular faces (`V' = V + k`, `E' = E + 3*k`, `F' = F + 2*k`) preserves exact Euler characteristic `(V + k) - (E + 3*k) + (F + 2*k) = V - E + F` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (TopoRefine 3D Triangle-Subdivision Euler-Characteristic Conservation) (Python `0/0/0`, `773310cd407ca6be`):** exact-Q/integer verification.
