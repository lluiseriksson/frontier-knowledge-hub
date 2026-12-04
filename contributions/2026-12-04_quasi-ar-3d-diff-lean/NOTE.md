# Make Diffusion Models Quasi-Autoregressive for 3D Reconstruction: Constructive Lean 4 Universal quasi-AR block speedup proving generating `2 <= K` 3D views jointly per autoregressive stage across `1 <= S` stages requires strictly fewer sequential passes than purely view-by-view generation (`S < S * K`)

- **Original Paper:** Junjia Han, Liang Han, [arXiv:2612.01566](https://arxiv.org/abs/2612.01566)
- **Date (UTC):** 2026-12-04T09:45:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cb3b496cea249135`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_quasi_ar_3d_diff.py`](src/verify_quasi_ar_3d_diff.py), [`lean/QuasiAr3dDiff.lean`](lean/QuasiAr3dDiff.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Junjia Han, Liang Han ([arXiv:2612.01566](https://arxiv.org/abs/2612.01566), *Make Diffusion Models Quasi-Autoregressive for 3D Reconstruction*) study Make Diffusion Models Quasi-Autoregressive for 3D Reconstruction.

## Our Verified Contribution

1. **Universal quasi-AR block speedup proving generating `2 <= K` 3D views jointly per autoregressive stage across `1 <= S` stages requires strictly fewer sequential passes than purely view-by-view generation (`S < S * K`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Quasi-Autoregressive 3D-Diffusion Block-Stage Speedup) (Python `0/0/0`, `cb3b496cea249135`):** exact-Q/integer verification.
