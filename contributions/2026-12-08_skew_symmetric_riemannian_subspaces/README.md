# Computing Invariant Subspaces of Skew-Symmetric Matrices with Riemannian Optimization (`arXiv:2612.11446`)

Pure-stdlib exact rational matrix verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of Real Spectral Decompositions $\Omega = Q(J_2 \otimes \Sigma)Q^\top$, Frobenius rank-$2r$ Eckart–Young truncations, and horizontal Riemannian gradients $\overline{\mathrm{grad}\, f}(V) = -\Omega V J + V \mathrm{sym}(\Omega_\parallel J)$ (arXiv:2612.11446):

- Exact $\mathbb{Q}$ verification of even/odd skew-symmetric spectral block decompositions, horizontal lift equivariance $\overline{\xi}_{VM} = \overline{\xi}_V M$, and tangent orthogonality on $\mathrm{St}(n, 2r)/\mathrm{OSp}$.

## Files
- `verify_skew_symmetric_riemannian_subspaces.py` — pure-stdlib zero-float skew-symmetric spectral verifier.
- `lean/SkewSymmetricRiemannianSubspaces.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
