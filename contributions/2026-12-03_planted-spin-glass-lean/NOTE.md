# Ground-State Search of Fully Connected Planted Ising Spin Glasses: Constructive Lean 4 Universal Z_2 Spin-Flip Invariance, Universal Planted-Ising Overlap Identity 2H(s) = 3 - (t·s)^2 & Zero-Axiom [] Ground-State Kernel

- **Original Paper:** Valerian Demaurex, Chesson Sipling, Massimiliano Di Ventra, [arXiv:2612.04236](https://arxiv.org/abs/2612.04236)
- **Date (UTC):** 2026-12-03T12:59:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b546f91db1db6327`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_planted_spin_glass.py`](src/verify_planted_spin_glass.py), [`lean/PlantedSpinGlass.lean`](lean/PlantedSpinGlass.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Valerian Demaurex, Chesson Sipling, and Massimiliano Di Ventra ([arXiv:2612.04236](https://arxiv.org/abs/2612.04236), *Efficient ground-state search of fully connected spin glasses with memcomputing*) study ground-state finding in fully connected Ising spin glasses with planted solutions.

## Our Verified Contribution

1. **Universal `Z_2` Spin-Flip Invariance `H(-s1,-s2,-s3) = H(s1,s2,s3)`, Universal Planted-Ising Overlap Completing-the-Square Identity `2*H(s) = 3 - (t1*s1 + t2*s2 + t3*s3)^2` (Global Optimality of `+-t`) & Zero-Axiom `[]` Planted Ground-State Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively global `Z_2` symmetry and planted ground-state optimality.
2. **Exhaustive 16-State `N=4` Planted Ising Spin-Glass (`E_gs = -6`, Degeneracy `2`) Audit (Python `0/0/0`):** certifies exact ground-state global optimality.
