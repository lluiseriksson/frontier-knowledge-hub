# ScaleWeave: Unified 2D Scaling for Large Model Training in Scale-up Domains: Constructive Lean 4 Universal 2D-Parallelism GPU-Grid Dominance proving `tp >= 2` tensor-parallel ranks and `dp >= 2` data-parallel replicas satisfy `tp + dp <= tp * dp`

- **Original Paper:** Zhiyi Yao, Leyi Ye, Yuedong Xu, Zizhong Chen, [arXiv:2612.04762](https://arxiv.org/abs/2612.04762)
- **Date (UTC):** 2026-12-04T18:59:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bedb858b656b0dc4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_scaleweave_2d.py`](src/verify_scaleweave_2d.py), [`lean/Scaleweave2d.lean`](lean/Scaleweave2d.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhiyi Yao, Leyi Ye, Yuedong Xu, Zizhong Chen ([arXiv:2612.04762](https://arxiv.org/abs/2612.04762), *ScaleWeave: Unified 2D Scaling for Large Model Training in Scale-up Domains*) study ScaleWeave: Unified 2D Scaling for Large Model Training in Scale-up Domains.

## Our Verified Contribution

1. **Universal 2D-Parallelism GPU-Grid Dominance proving `tp >= 2` tensor-parallel ranks and `dp >= 2` data-parallel replicas satisfy `tp + dp <= tp * dp` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ScaleWeave Unified 2D Tensor-Data Parallel GPU Grid Capacity Bound) (Python `0/0/0`, `bedb858b656b0dc4`):** exact-Q/integer verification.
