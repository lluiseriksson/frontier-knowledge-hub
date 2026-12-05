# Sweep #6205 — From the beam propagation method to full-wave vectorial solutions: a fixed-point split-step forward model for optical diffraction tomography and nanophotonics: Constructive Lean 4 Universal Fixed-Point Sweep Decomposition proving `2 <= nIter` fixed-point iterations over `1 <= nSlices` axial slices require strictly more steps than a single BPM pass `nSlices < nSlices * nIter` with exact refinement overhead `nSlices + nSlices * (nIter - 1) = nSlices * nIter`. (`arXiv:2612.06209`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Nicolas Barré ([arXiv:2612.06209](https://arxiv.org/abs/2612.06209))
- **Contribution:** `contributions/2026-12-04_odt-fp-splitst-lean` (#5992)
- **Verification:** Python `0/0/0` (`e454994ec0b042f4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Fixed-Point Sweep Decomposition proving `2 <= nIter` fixed-point iterations over `1 <= nSlices` axial slices require strictly more steps than a single BPM pass `nSlices < nSlices * nIter` with exact refinement overhead `nSlices + nSlices * (nIter - 1) = nSlices * nIter`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Fixed-Point Split-Step Vectorial ODT Forward-Sweep Work Identity) (`0/0/0`):** exact arithmetic audit (`e454994ec0b042f4`).
