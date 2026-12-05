# PINN-Slicer: Exploiting Rotational Symmetry to Solve the Photon Orbit Equation Around a Black Hole: Constructive Lean 4 Universal Photon-Sphere Separation proving Schwarzschild photon-sphere radius `rPh` satisfying `2 * rPh = 3 * rHor` for positive horizon radius `1 <= rHor` obeys `rHor < rPh` and `2 * (rPh - rHor) = rHor`.

- **Original Paper:** Claire David, Tlotlo Oepeng, Harrison B. Prosper, [arXiv:2611.33953](https://arxiv.org/abs/2611.33953)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e8f91728a6a0aa63`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pinn_slicer_bh.py`](src/verify_pinn_slicer_bh.py), [`lean/PinnSlicerBh.lean`](lean/PinnSlicerBh.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Claire David, Tlotlo Oepeng, Harrison B. Prosper ([arXiv:2611.33953](https://arxiv.org/abs/2611.33953), *PINN-Slicer: Exploiting Rotational Symmetry to Solve the Photon Orbit Equation Around a Black Hole*) study PINN-Slicer: Exploiting Rotational Symmetry to Solve the Photon Orbit Equation Around a Black Hole.

## Our Verified Contribution

1. **Universal Photon-Sphere Separation proving Schwarzschild photon-sphere radius `rPh` satisfying `2 * rPh = 3 * rHor` for positive horizon radius `1 <= rHor` obeys `rHor < rPh` and `2 * (rPh - rHor) = rHor`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Schwarzschild Black-Hole Photon-Sphere vs Event-Horizon 3:2 Separation Law) (Python `0/0/0`, `e8f91728a6a0aa63`):** exact-Q/integer verification.
