# Sweep #7495 — Phono3GPU: GPU-Accelerated Linear Tetrahedron Integration for Phonon Thermal Transport: Constructive Lean 4 Universal GPU Tetrahedron Speedup proving GPU-accelerated linear-tetrahedron runtime `1 <= tGpu` strictly below multi-core CPU phono3py runtime `tCpu` (`tGpu < tCpu`) saves `tCpu - tGpu` time with `1 ≤ tCpu - tGpu`, `tCpu - tGpu < tCpu`, and `(tCpu - tGpu) + tGpu = tCpu`. (`arXiv:2611.33912`)

- **Date (UTC):** 2026-12-05T15:13:18Z
- **Original author(s):** Jinhyeong Jo, Sungwoo Kang, Byungju Lee et al. ([arXiv:2611.33912](https://arxiv.org/abs/2611.33912))
- **Contribution:** `contributions/2026-12-04_phono3gpu-tet-lean` (#7227)
- **Verification:** Python `0/0/0` (`e2947fcae6fcafd4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal GPU Tetrahedron Speedup proving GPU-accelerated linear-tetrahedron runtime `1 <= tGpu` strictly below multi-core CPU phono3py runtime `tCpu` (`tGpu < tCpu`) saves `tCpu - tGpu` time with `1 ≤ tCpu - tGpu`, `tCpu - tGpu < tCpu`, and `(tCpu - tGpu) + tGpu = tCpu`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Phono3GPU Linear-Tetrahedron Three-Phonon Scattering Integration Speedup Bound) (`0/0/0`):** exact arithmetic audit (`e2947fcae6fcafd4`).
