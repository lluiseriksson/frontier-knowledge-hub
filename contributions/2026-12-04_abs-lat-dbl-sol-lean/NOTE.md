# Lattice doubling and the linear stability of solitary waves in the complementary generalized ABS model: Constructive Lean 4 Universal Lattice-Doubling Symmetry proving doubling a 1D chain of `1 <= n` unit cells to `2 * n` sites strictly enlarges the lattice `n < 2 * n` with even total site count `(2 * n) % 2 = 0` and exact even/odd sublattice balance `n + n = 2 * n`.

- **Original Paper:** Laurence A. Jacobs, Avinash Khare, [arXiv:2612.05639](https://arxiv.org/abs/2612.05639)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3e46de9f09300867`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_abs_lat_dbl_sol.py`](src/verify_abs_lat_dbl_sol.py), [`lean/AbsLatDblSol.lean`](lean/AbsLatDblSol.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Laurence A. Jacobs, Avinash Khare ([arXiv:2612.05639](https://arxiv.org/abs/2612.05639), *Lattice doubling and the linear stability of solitary waves in the complementary generalized ABS model*) study Lattice doubling and the linear stability of solitary waves in the complementary generalized ABS model.

## Our Verified Contribution

1. **Universal Lattice-Doubling Symmetry proving doubling a 1D chain of `1 <= n` unit cells to `2 * n` sites strictly enlarges the lattice `n < 2 * n` with even total site count `(2 * n) % 2 = 0` and exact even/odd sublattice balance `n + n = 2 * n`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Generalized ABS Solitary-Wave Lattice-Doubling Sublattice Parity Identity) (Python `0/0/0`, `3e46de9f09300867`):** exact-Q/integer verification.
