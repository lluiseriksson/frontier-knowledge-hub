# Continuous & Discrete Lattice Diffraction via Wiener-Hopf: Constructive Lean 4 Universal Laurent Kernel Factorization, 5-Point Lattice Harmonic-Saddle Annihilation & Zero-Axiom [] O(h^2) Continuum-Limit Kernel

- **Original Paper:** A. I. Korolkov, R. C. Assier, A. V. Kisil, [arXiv:2612.04082](https://arxiv.org/abs/2612.04082)
- **Date (UTC):** 2026-12-03T11:43:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`07460cbdb9a7596f`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_discrete_diffraction_wiener_hopf.py`](src/verify_discrete_diffraction_wiener_hopf.py), [`lean/DiscreteDiffractionWienerHopf.lean`](lean/DiscreteDiffractionWienerHopf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

A. I. Korolkov, R. C. Assier, and A. V. Kisil ([arXiv:2612.04082](https://arxiv.org/abs/2612.04082), *Continuous diffraction problems as inner solutions of discrete diffraction problems*) derive continuum diffraction solutions as inner asymptotics of discrete square-lattice Wiener-Hopf diffraction problems.

## Our Verified Contribution

1. **Universal Cleared Laurent Wiener-Hopf Factorization `r*(z^2+1) - (r^2+1)*z = -(1 - r*z)*(z - r)`, Universal 5-Point Square-Lattice Annihilation of Affine & Harmonic Saddle `x^2 - y^2` Polynomials & Zero-Axiom `[]` `r = 1/2` / `4*h^2` Continuum-Error Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact discrete Wiener-Hopf splitting and harmonicity.
2. **Multi-Parameter Laurent Wiener-Hopf Grid, Degree-3 Harmonic Polynomial Annihilation & Exact `O(h^2)` Continuum Limit Error `4*h^2` on `x^4 + y^4` Audit (Python `0/0/0`):** certifies exact discrete-to-continuum matching.
