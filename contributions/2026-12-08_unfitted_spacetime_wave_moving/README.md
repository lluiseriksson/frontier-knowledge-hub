# Unfitted Space-Time Methods for the First-Order Wave System on Moving Domains (`arXiv:2612.11422`)

Pure-stdlib exact rational verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of space-time wave integration-by-parts skew-symmetry, coercive stabilization $(AU,U)+N_h(U,U)=\gamma_N\|\rho\|^2$, and ghost-penalty inverse trace inequalities (arXiv:2612.11422):

- Exact $\mathbb{Q}$ verification of discrete 1D/2D wave operator skew-symmetry $(AU, V) + (U, AV) = \text{boundary flux}$, discrete commutator bounds $C(\varphi)\Delta t\|u\|$, and Oswald patch jump estimates.

## Files
- `verify_unfitted_spacetime_wave_moving.py` — pure-stdlib zero-float space-time wave DG verifier.
- `lean/UnfittedSpacetimeWaveMoving.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
