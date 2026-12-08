# Sweep #18192 — Non-Uniform Rods & Fourier Quasicrystals (`arXiv:2612.06819`, Cycle #1520)

- **Date:** 2026-12-08
- **Paper:** *Non-Uniform Rods and a Family of Fourier Quasicrystals with a Common Spectrum*, `arXiv:2612.06819` (`Spectral Geometry / Quantum Graphs & Fourier Quasicrystals (math.SP, math-ph)`)
- **Contribution:** [#17020 — `contributions/2026-12-08_nonuniform_rod_fourier_quasicrystal/NOTE.md`](../contributions/2026-12-08_nonuniform_rod_fourier_quasicrystal/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18222` | **Lemma ID:** `LEM-2026-12-08-333316879`
- **Verification:** **CLEAN PASS** — python -W error verify_nonuniform_rod_fourier_quasicrystal.py -> CHECKS=59/59, OVERALL: ALL PASS; lean -DwarningAsError=true NonuniformRodFourierQuasicrystal.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `9e0ae7bf231963152e74de80f29a61c6b0b6e75642012f3b651256998ab9d409`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact vertex scattering unitarity r_j^2 + t_j^2 = 1, det(sigma_j) = -1, and sigma_j^2 = I_2 for r_j = (w_j - w_{j+1})/(w_j + w_{j+1})
Exact multilinear secular Lee-Yang polynomial F(zeta_1,...,zeta_N) matching det(I - Z*S) over concrete rational bond lengths and weights for N = 2, 3, 4
Run-decomposition cut/transmission invariance preserving r_{a-1}*r_b non-vanishing and self-reciprocity of the weight-independent spectrum
