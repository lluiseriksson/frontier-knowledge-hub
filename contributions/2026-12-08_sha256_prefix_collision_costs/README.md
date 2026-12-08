# Cycle #1997 — Exact Prefix Counts & MAJ–CH Cancellation in 39-Step SHA-256 (`arXiv:2612.11613`)

- **Paper:** Sebastian R. Wain, *Exact Prefix Counts and Conditional Collision Costs for 39-Step SHA-256*, [`arXiv:2612.11613`](https://arxiv.org/abs/2612.11613) (`cs.CR`).
- **Verification scripts:**
  - Zero-float exact 32-bit/rational verifier: [`verify_sha256_prefix_collision_costs.py`](./verify_sha256_prefix_collision_costs.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, 0 sorry, 0 bad axioms): [`lean/Sha256PrefixCollisionCosts.lean`](./lean/Sha256PrefixCollisionCosts.lean)

## Verified Core Results
1. **SHA-256 Round Boolean Algebra & `MAJ–CH` Cancellation (`lem:cancel`, `eq:supp`):** For bitwise $\mathrm{MAJ}(a,b,c) = (a\wedge b)\oplus(a\wedge c)\oplus(b\wedge c)$ and $\mathrm{CH}(e,f,g) = (e\wedge f)\oplus(\neg e\wedge g)$, the condition $a\oplus b = \neg e$ triggers exact per-bit algebraic cancellation between $\mathrm{MAJ}(a,b,z)$ and $\mathrm{CH}(e,f,z)$, eliminating nonlinear $z$-dependence across dense spine rounds.
2. **Exact Step Compression & Conditional Density Factorization (`thm:dualq0`, `thm:transfer`):** Round functions $T_1, T_2$, 32-bit modular rotations $\Sigma_0, \Sigma_1, \sigma_1$, exact vector inversion of candidate $Q_0(W_1), Q_0(W_2)$, and expected survivor ratio $2^{-32} \mathbb{E}_{\mathrm{CV}}[H(\mathrm{CV})] = |S|/2^{96}$.
