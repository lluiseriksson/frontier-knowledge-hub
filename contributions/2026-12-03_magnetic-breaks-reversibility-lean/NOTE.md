# Eliminating Reversible Orbits via Magnetic Perturbation: Constructive Lean 4 Universal Classical Time-Reversal Invariance, Universal Nonzero Magnetic Asymmetry H_mag(-p) - H_mag(p) = 4*A*p != 0 & Zero-Axiom [] Kernel

- **Original Paper:** Shahriar Aslani, Abdol-Reza Mansouri, Daniel Offin, [arXiv:2612.02747](https://arxiv.org/abs/2612.02747)
- **Date (UTC):** 2026-12-03T14:18:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a1162faca4570d6b`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_magnetic_breaks_reversibility.py`](src/verify_magnetic_breaks_reversibility.py), [`lean/MagneticBreaksReversibility.lean`](lean/MagneticBreaksReversibility.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shahriar Aslani, Abdol-Reza Mansouri, and Daniel Offin ([arXiv:2612.02747](https://arxiv.org/abs/2612.02747), *Eliminating Reversible Orbits*) refine the theory of reversible Hamiltonians and prove that adding a generic magnetic term to a classical Hamiltonian eliminates all reversible orbits.

## Our Verified Contribution

1. **Universal Classical Hamiltonian Time-Reversal Invariance (`(-p)^2 + V = p^2 + V`), Universal Magnetic Reversibility-Breaking Theorem (`H_mag(-p, A, V) - H_mag(p, A, V) = 4*A*p != 0` for EVERY `p != 0, A != 0`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact classical time-reversal symmetry and strict magnetic symmetry breaking.
2. **Exact-Q Classical Reversibility (`0`) vs Magnetic Shift (`15/4 != 0`) Audit (Python `0/0/0`):** certifies exact rational Hamiltonian asymmetry.
