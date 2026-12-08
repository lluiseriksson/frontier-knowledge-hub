# Killing Tensors and Moment-Image Normalization for Symmetric Spaces (`arXiv:2612.11397`)

Pure-stdlib exact polynomial Poisson-bracket verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of Killing-integral centralizers, Poisson-algebra grading, and integral closures on $T^*X$ (arXiv:2612.11397):

- Exact $\mathbb{Q}[q, p]$ verification of canonical Poisson brackets $\{f, g\} = \sum (\partial_{q_i}f \partial_{p_i}g - \partial_{p_i}f \partial_{q_i}g)$, Jacobi identities, centralizer subalgebra closure, and generic rank-$r$ torus dimension formulas.

## Files
- `verify_killing_tensors_symmetric_spaces.py` — pure-stdlib zero-float Poisson centralizer verifier.
- `lean/KillingTensorsSymmetricSpaces.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
