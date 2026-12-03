# Doyle-Potemin Canonical Form of Homogeneous Hamiltonian Operators: Constructive Lean 4 Universal Adjoint-Parity Invariance, Order-2 Skew-Bilinear Law & Zero-Axiom [] Hierarchy Kernel

- **Original Paper:** M. Casati & R. Vitolo, [arXiv:2612.04213](https://arxiv.org/abs/2612.04213)
- **Date (UTC):** 2026-12-03T09:22:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0e9ed2c078471f5a`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_doyle_potemin_hamiltonian_operators.py`](src/verify_doyle_potemin_hamiltonian_operators.py), [`lean/DoylePoteminHamiltonianOperators.lean`](lean/DoylePoteminHamiltonianOperators.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

M. Casati and R. Vitolo ([arXiv:2612.04213](https://arxiv.org/abs/2612.04213), *Doyle-Potemin canonical form of homogeneous Hamiltonian operators*) prove that every nondegenerate homogeneous Hamiltonian operator of arbitrary order factorizes in flat coordinates as `P = d_x o Q o d_x`.

## Our Verified Contribution

1. **Universal Doyle-Potemin Adjoint-Sign Invariance `((-1)*s)*(-1) = s`, Universal Order-2 Skew-Bilinear Identity & Zero-Axiom `[]` Order-Hierarchy Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively that sandwiching any operator `Q` by `d_x` preserves formal skew-adjointness across all orders, proves bilinear skew-symmetry for skew `Q_0`, and certifies the `ord(P) = ord(Q) + 2` hierarchy.
2. **Exact Polynomial Bump Integration-by-Parts Audit for Orders `2, 3, 4` (Python `0/0/0`):** computes exact rational integrals `<f, P_k g> = -<P_k f, g>` on compactly-supported polynomial bump functions for `P_2`, `P_3` (with non-constant `b(x) = 1+2x+x^2`), and `P_4`.
