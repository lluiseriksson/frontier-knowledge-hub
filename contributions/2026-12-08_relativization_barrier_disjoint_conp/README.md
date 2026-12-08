# Relativization Barrier for the Q versus Q' Question (`arXiv:2612.11447`)

Pure-stdlib exact integer verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of superpolynomial oracle stage recurrences and relativization bounds for disjoint coNP pairs vs TFNP (arXiv:2612.11447):

- Exact verification of the doubly-exponential oracle stage tower $s_{i+1} = s_i^2$, diagonalization threshold separation $d_i < s_{i+1}$, and polynomial-clock cap $p_j(d_i) < s_{i + \lceil \log j \rceil + 2}$.
- Verification of disjointness ($S \cap D = \emptyset$) and linear-time stage lookup across oracle encodings.

## Files
- `verify_relativization_barrier_disjoint_conp.py` — pure-stdlib zero-float oracle-stage verifier.
- `lean/RelativizationBarrierDisjointConp.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
