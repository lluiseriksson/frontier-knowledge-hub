# Geometry-Aware Neural Rendering for High-Resolution Novel View Synthesis: Constructive Lean 4 Universal Depth-Guided Sample-Pruning Savings proving pruning `nPrune >= 1` empty-space ray samples (`nKeep + nPrune = nFull`) per pixel across `nPix >= 1` pixels strictly reduces MLP evaluations `nPix * nKeep < nPix * nFull`

- **Original Paper:** Jialiang Wang, Runmin Zhang, Wuhao Tan, Zhu Yu, Qi Zhang, Ying Feng, Si-Yuan Cao, Huaqi Zhang, Hui-Liang Shen, [arXiv:2612.04927](https://arxiv.org/abs/2612.04927)
- **Date (UTC):** 2026-12-04T18:59:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0c955804acd2c1f6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_geom_aware_nvs.py`](src/verify_geom_aware_nvs.py), [`lean/GeomAwareNvs.lean`](lean/GeomAwareNvs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jialiang Wang, Runmin Zhang, Wuhao Tan, Zhu Yu, Qi Zhang, Ying Feng, Si-Yuan Cao, Huaqi Zhang, Hui-Liang Shen ([arXiv:2612.04927](https://arxiv.org/abs/2612.04927), *Geometry-Aware Neural Rendering for High-Resolution Novel View Synthesis*) study Geometry-Aware Neural Rendering for High-Resolution Novel View Synthesis.

## Our Verified Contribution

1. **Universal Depth-Guided Sample-Pruning Savings proving pruning `nPrune >= 1` empty-space ray samples (`nKeep + nPrune = nFull`) per pixel across `nPix >= 1` pixels strictly reduces MLP evaluations `nPix * nKeep < nPix * nFull` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Geometry-Aware High-Resolution NVS Ray-Sample Pruning Savings Bound) (Python `0/0/0`, `0c955804acd2c1f6`):** exact-Q/integer verification.
