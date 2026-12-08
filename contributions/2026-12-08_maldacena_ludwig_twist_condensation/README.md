# Cycle #2037 — Maldacena–Ludwig Wall Dual Bosonization & Jordan–Wigner Lattice Algebra (`arXiv:2612.11524`)

- **Paper:** Boris De Vos, Tokiro Numasawa, Masataka Watanabe, Atsushi Ueda, *Building the Maldacena-Ludwig Wall by Condensing Twist Fields*, [`arXiv:2612.11524`](https://arxiv.org/abs/2612.11524) (`cond-mat.str-el`, `hep-th`).
- **Verification scripts:**
  - Zero-float exact algebraic verifier: [`verify_maldacena_ludwig_twist_condensation.py`](./verify_maldacena_ludwig_twist_condensation.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/MaldacenaLudwigTwistCondensation.lean`](./lean/MaldacenaLudwigTwistCondensation.lean)

## Verified Core Results
1. **Chiral–Dual Bosonization Change of Variables (`manuscript.tex`):** Exact rational/algebraic verification that $\varphi^a = \tfrac{1}{2}(\phi_R^a - \phi_L^a)$ and $\theta^a = -\tfrac{1}{2}(\phi_R^a + \phi_L^a)$ invert cleanly via $\phi_R^a = \varphi^a - \theta^a$, $\phi_L^a = -(\varphi^a + \theta^a)$ and swap cleanly under parity reflection.
2. **Jordan–Wigner XY & Andreev Pairing Pauli Algebra (`eq:bulkhamiltonian`, `eq:massbilinear1`, `eq:andreevbilinear1`):** Exact Gaussian-integer (`Z[i]`) Pauli matrix verification of $X^2 = Y^2 = Z^2 = I$, $[X_1 X_2, Y_1 Y_2] = 0$, spectrum $\{\pm 2, 0\}$ of $X_1 X_2 \pm Y_1 Y_2$, and staggered fermion mass projection $\frac{1}{2}(1+Z) \in \{0, 1\}$.
