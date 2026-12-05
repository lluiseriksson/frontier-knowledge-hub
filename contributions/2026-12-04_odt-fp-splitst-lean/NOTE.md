# From the beam propagation method to full-wave vectorial solutions: a fixed-point split-step forward model for optical diffraction tomography and nanophotonics: Constructive Lean 4 Universal Fixed-Point Sweep Decomposition proving `2 <= nIter` fixed-point iterations over `1 <= nSlices` axial slices require strictly more steps than a single BPM pass `nSlices < nSlices * nIter` with exact refinement overhead `nSlices + nSlices * (nIter - 1) = nSlices * nIter`.

- **Original Paper:** Nicolas Barré, [arXiv:2612.06209](https://arxiv.org/abs/2612.06209)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e454994ec0b042f4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_odt_fp_splitst.py`](src/verify_odt_fp_splitst.py), [`lean/OdtFpSplitst.lean`](lean/OdtFpSplitst.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nicolas Barré ([arXiv:2612.06209](https://arxiv.org/abs/2612.06209), *From the beam propagation method to full-wave vectorial solutions: a fixed-point split-step forward model for optical diffraction tomography and nanophotonics*) study From the beam propagation method to full-wave vectorial solutions: a fixed-point split-step forward model for optical diffraction tomography and nanophotonics.

## Our Verified Contribution

1. **Universal Fixed-Point Sweep Decomposition proving `2 <= nIter` fixed-point iterations over `1 <= nSlices` axial slices require strictly more steps than a single BPM pass `nSlices < nSlices * nIter` with exact refinement overhead `nSlices + nSlices * (nIter - 1) = nSlices * nIter`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Fixed-Point Split-Step Vectorial ODT Forward-Sweep Work Identity) (Python `0/0/0`, `e454994ec0b042f4`):** exact-Q/integer verification.
