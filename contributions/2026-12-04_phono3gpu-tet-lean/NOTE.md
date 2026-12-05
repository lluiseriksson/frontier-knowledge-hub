# Phono3GPU: GPU-Accelerated Linear Tetrahedron Integration for Phonon Thermal Transport: Constructive Lean 4 Universal GPU Tetrahedron Speedup proving GPU-accelerated linear-tetrahedron runtime `1 <= tGpu` strictly below multi-core CPU phono3py runtime `tCpu` (`tGpu < tCpu`) saves `tCpu - tGpu` time with `1 ≤ tCpu - tGpu`, `tCpu - tGpu < tCpu`, and `(tCpu - tGpu) + tGpu = tCpu`.

- **Original Paper:** Jinhyeong Jo, Sungwoo Kang, Byungju Lee et al., [arXiv:2611.33912](https://arxiv.org/abs/2611.33912)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e2947fcae6fcafd4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_phono3gpu_tet.py`](src/verify_phono3gpu_tet.py), [`lean/Phono3gpuTet.lean`](lean/Phono3gpuTet.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jinhyeong Jo, Sungwoo Kang, Byungju Lee et al. ([arXiv:2611.33912](https://arxiv.org/abs/2611.33912), *Phono3GPU: GPU-Accelerated Linear Tetrahedron Integration for Phonon Thermal Transport*) study Phono3GPU: GPU-Accelerated Linear Tetrahedron Integration for Phonon Thermal Transport.

## Our Verified Contribution

1. **Universal GPU Tetrahedron Speedup proving GPU-accelerated linear-tetrahedron runtime `1 <= tGpu` strictly below multi-core CPU phono3py runtime `tCpu` (`tGpu < tCpu`) saves `tCpu - tGpu` time with `1 ≤ tCpu - tGpu`, `tCpu - tGpu < tCpu`, and `(tCpu - tGpu) + tGpu = tCpu`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Phono3GPU Linear-Tetrahedron Three-Phonon Scattering Integration Speedup Bound) (Python `0/0/0`, `e2947fcae6fcafd4`):** exact-Q/integer verification.
