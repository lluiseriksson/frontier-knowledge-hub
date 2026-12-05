# Closures for drag, lift, and torque for dynamic arrays of spherocylinders using an Immersed Boundary Method: Constructive Lean 4 Universal Spherocylinder Total-Length Decomposition proving a cylinder shaft `lCyl` capped by two hemispheres of radius `1 <= rCap` has total tip-to-tip length `lCyl + 2 * rCap > lCyl` with exact hemispherical cap contribution `(lCyl + 2 * rCap) - lCyl = 2 * rCap`.

- **Original Paper:** R. Panjabi, A.H. Huijgen, M.W. Baltussen, [arXiv:2612.05258](https://arxiv.org/abs/2612.05258)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`20d795c2a2188f6a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_spherocyl_ibm_cl.py`](src/verify_spherocyl_ibm_cl.py), [`lean/SpherocylIbmCl.lean`](lean/SpherocylIbmCl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

R. Panjabi, A.H. Huijgen, M.W. Baltussen ([arXiv:2612.05258](https://arxiv.org/abs/2612.05258), *Closures for drag, lift, and torque for dynamic arrays of spherocylinders using an Immersed Boundary Method*) study Closures for drag, lift, and torque for dynamic arrays of spherocylinders using an Immersed Boundary Method.

## Our Verified Contribution

1. **Universal Spherocylinder Total-Length Decomposition proving a cylinder shaft `lCyl` capped by two hemispheres of radius `1 <= rCap` has total tip-to-tip length `lCyl + 2 * rCap > lCyl` with exact hemispherical cap contribution `(lCyl + 2 * rCap) - lCyl = 2 * rCap`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Spherocylinder Aspect-Length Geometry Identity for IBM Closures) (Python `0/0/0`, `20d795c2a2188f6a`):** exact-Q/integer verification.
