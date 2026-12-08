# A Dual-Norm Power Method for Nonlinear Eigenproblems and Submodular Set Functions (`arXiv:2612.11375`)

Pure-stdlib exact rational verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of monotone dual Rayleigh quotients $R_*(\zeta^k) \le R_*(\zeta^{k+1})$, dual eigenvector fixed points, and Lovász-extension submodular norms (arXiv:2612.11375):

- Exact $\mathbb{Q}$ verification of strict Rayleigh quotient ascent $R_*(\zeta^k) \le R_*(\zeta^{k+1})$, Fenchel–Young equality $\langle \zeta, u \rangle = \|u\|_X \|\zeta\|_{X^*}$, and submodular Lovász functional evaluations.

## Files
- `verify_dual_norm_power_submodular.py` — pure-stdlib zero-float dual Rayleigh & Lovász verifier.
- `lean/DualNormPowerSubmodular.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
