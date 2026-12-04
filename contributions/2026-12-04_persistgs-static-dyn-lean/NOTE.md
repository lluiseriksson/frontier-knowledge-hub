# PersistGS: Persistence-Aware Gaussian Mapping in Changing Environments: Constructive Lean 4 Universal Gaussian persistence conservation proving culling `1 <= gTr` transient scene Gaussians strictly shrinks the persistent map relative to the raw snapshot (`gSt < gSt + gTr` and `(gSt + gTr) - gSt = gTr`)

- **Original Paper:** Fan Guo, Yuhang Lin, Xingyu Zeng, Xinzhu Ma, [arXiv:2612.01364](https://arxiv.org/abs/2612.01364)
- **Date (UTC):** 2026-12-04T09:45:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9b2b4fe92417a6de`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_persistgs_static_dyn.py`](src/verify_persistgs_static_dyn.py), [`lean/PersistgsStaticDyn.lean`](lean/PersistgsStaticDyn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Fan Guo, Yuhang Lin, Xingyu Zeng, Xinzhu Ma ([arXiv:2612.01364](https://arxiv.org/abs/2612.01364), *PersistGS: Persistence-Aware Gaussian Mapping in Changing Environments*) study PersistGS: Persistence-Aware Gaussian Mapping in Changing Environments.

## Our Verified Contribution

1. **Universal Gaussian persistence conservation proving culling `1 <= gTr` transient scene Gaussians strictly shrinks the persistent map relative to the raw snapshot (`gSt < gSt + gTr` and `(gSt + gTr) - gSt = gTr`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PersistGS Static-vs-Transient Gaussian-Map Partition) (Python `0/0/0`, `9b2b4fe92417a6de`):** exact-Q/integer verification.
