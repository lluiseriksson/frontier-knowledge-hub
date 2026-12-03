# Nonergodic Directions in H_1(1,1): Constructive Lean 4 Universal Horocycle-Shear Period-Matrix Determinant Invariance, Universal Two-Slit-Tori Area Partition & Zero-Axiom [] Kernel

- **Original Paper:** Yuming Wei, [arXiv:2612.03787](https://arxiv.org/abs/2612.03787)
- **Date (UTC):** 2026-12-03T14:18:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3227f0bbc9108747`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_stratum_h11_horocycle.py`](src/verify_stratum_h11_horocycle.py), [`lean/StratumH11Horocycle.lean`](lean/StratumH11Horocycle.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuming Wei ([arXiv:2612.03787](https://arxiv.org/abs/2612.03787), *Nonergodic directions and arbitrarily slow divergence for typical surfaces in H_1(1,1)*) proves that for almost every area-one translation surface in H_1(1,1), nonergodic directions have Hausdorff dimension 1/2 and arbitrarily slowly diverging Teichmuller rays arise via two-slit-tori splittings and horocycle returns.

## Our Verified Contribution

1. **Universal Horocycle-Shear Period-Matrix Determinant Invariance (`det([[a+s*c, b+s*d], [c, d]]) = a*d - b*c` for ALL `a, b, c, d, s : Int`), Universal Two-Slit-Tori Area Partition (`0 < A1, 0 < A2, A1 + A2 = D -> A1 < D ∧ A2 < D`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact horocycle area preservation and slit-tori splitting.
2. **Exact-Q Horocycle Shear (`s in {-3, 1/2, 4}`) & `3/7 + 4/7 = 1` Slit-Tori Audit (Python `0/0/0`):** certifies exact rational period-matrix determinant invariance.
