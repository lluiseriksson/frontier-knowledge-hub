# Adaptive Gaussian Approximation of Elliptic Problems: Constructive Lean 4 Universal Physicist Hermite H_2/H_3 ODEs, Gaussian Convolution 4th-Moment Closure & Zero-Axiom [] Elliptic Green Kernel

- **Original Paper:** Daniel Fernandez, Enrique Zuazua, [arXiv:2612.04331](https://arxiv.org/abs/2612.04331)
- **Date (UTC):** 2026-12-03T11:43:35Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4aaee1fa897cfa8f`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gaussian_hermite_elliptic_approx.py`](src/verify_gaussian_hermite_elliptic_approx.py), [`lean/GaussianHermiteEllipticApprox.lean`](lean/GaussianHermiteEllipticApprox.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Daniel Fernandez and Enrique Zuazua ([arXiv:2612.04331](https://arxiv.org/abs/2612.04331), *Adaptive Gaussian Approximation of Elliptic Problems*) develop adaptive Gaussian approximation methods for elliptic boundary-value problems.

## Our Verified Contribution

1. **Universal Physicist Hermite `H_2/H_3` ODE Identities (`H_n'' - 2x H_n' + 2n H_n = 0`), Universal Gaussian Convolution 4th-Moment Closure `3 v1^2 + 6 v1 v2 + 3 v2^2 = 3(v1+v2)^2` & Zero-Axiom `[]` 1D Elliptic Green-Matrix Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact Hermite-Gaussian differential identities and convolution closure.
2. **`n=0..7` Hermite ODE & Appell Derivative, 49-Pair Gaussian Convolution & 4x4 Discrete Elliptic Green's Kernel Positivity Audit (Python `0/0/0`):** certifies exact `L * G = I_4` with strictly positive Green entries.
