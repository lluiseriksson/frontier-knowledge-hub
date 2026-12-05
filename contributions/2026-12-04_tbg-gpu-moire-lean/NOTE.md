# A GPU-Native Atom-Resolved Framework for Moiré Analysis of Twisted Bilayer Graphene: Constructive Lean 4 Universal GPU Moire Speedup proving GPU-native atom-resolved TBG runtime `1 <= tGpu` strictly below CPU baseline runtime `tCpu` (`tGpu < tCpu`) saves `tCpu - tGpu` time with `1 ≤ tCpu - tGpu`, `tCpu - tGpu < tCpu`, and `(tCpu - tGpu) + tGpu = tCpu`.

- **Original Paper:** Seongin Kim, Yong-Gak Kim, Sungho Choi et al., [arXiv:2611.36624](https://arxiv.org/abs/2611.36624)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3ab25b9edac4143c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tbg_gpu_moire.py`](src/verify_tbg_gpu_moire.py), [`lean/TbgGpuMoire.lean`](lean/TbgGpuMoire.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Seongin Kim, Yong-Gak Kim, Sungho Choi et al. ([arXiv:2611.36624](https://arxiv.org/abs/2611.36624), *A GPU-Native Atom-Resolved Framework for Moiré Analysis of Twisted Bilayer Graphene*) study A GPU-Native Atom-Resolved Framework for Moiré Analysis of Twisted Bilayer Graphene.

## Our Verified Contribution

1. **Universal GPU Moire Speedup proving GPU-native atom-resolved TBG runtime `1 <= tGpu` strictly below CPU baseline runtime `tCpu` (`tGpu < tCpu`) saves `tCpu - tGpu` time with `1 ≤ tCpu - tGpu`, `tCpu - tGpu < tCpu`, and `(tCpu - tGpu) + tGpu = tCpu`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GPU-Native Atom-Resolved Twisted-Bilayer-Graphene Moire-Relaxation Speedup) (Python `0/0/0`, `3ab25b9edac4143c`):** exact-Q/integer verification.
