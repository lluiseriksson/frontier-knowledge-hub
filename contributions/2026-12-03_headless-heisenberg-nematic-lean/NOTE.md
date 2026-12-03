# Headless Heisenberg Spins on Triangular Lattice (BKT-Like Nematic Order): Constructive Lean 4 Universal Z_2 Head-Tail Quadrupole Invariance ((-sa)*(-sb) = sa*sb), Unit-Sphere Tracelessness & Zero-Axiom [] (2,3,6)/7 Kernel

- **Original Paper:** Kazuya Saito, [arXiv:2612.03731](https://arxiv.org/abs/2612.03731)
- **Date (UTC):** 2026-12-03T17:02:02Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`298d5c23d5441136`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_headless_heisenberg_nematic.py`](src/verify_headless_heisenberg_nematic.py), [`lean/HeadlessHeisenbergNematic.lean`](lean/HeadlessHeisenbergNematic.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kazuya Saito ([arXiv:2612.03731](https://arxiv.org/abs/2612.03731), *Lattice-Assisted Ordering of Headless Heisenberg Spins into a BKT-like State on a Triangular Lattice*) demonstrates a BKT-like quasi-long-range nematic phase for headless Heisenberg spins with three-body triangular-plaquette interactions.

## Our Verified Contribution

1. **Universal Headless-Spin `Z_2` Nematic Quadrupole Invariance (`(-sa)*(-sb) = sa*sb`), Unit-Sphere Quadrupole Tracelessness (`sx^2 + sy^2 + sz^2 = R^2 -> sum (3*s_i^2 - R^2) = 0`) & Zero-Axiom `[]` `(2, 3, 6)/7` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** certifies exact nematic tensor symmetry and tracelessness.
2. **Exact-Q `3×3` Nematic Quadrupole Tensor Audit (Python `0/0/0`):** checks `9/9` `Z_2`-invariant entries and `tr(Q) = 0`.
