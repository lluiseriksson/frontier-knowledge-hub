# A Schubert Sandwich: #P-Hardness and Conditional Completeness (`arXiv:2612.11453`)

Pure-stdlib exact integer/combinatorial verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of bipartite orientation reductions, interval allocations, and spaced Schubert permutations (arXiv:2612.11453):

- Exact enumeration over small 3-CNF instances confirming exact preservation modulo $2^s$ between $\#\mathrm{SAT}(F)$ and bounded-indegree ($b_v, \deg(v)-b_v \in \{0,1,2\}$) bipartite graph orientations.
- Exact symmetric-group Coxeter verification of disjoint spaced-cut Schubert factorization $\sigma_v = \prod_{p=1}^S \sigma_{v_p}$ for $k_{p+1} - k_p \ge r + 1$.

## Files
- `verify_schubert_sandwich_sharp_p_hardness.py` — pure-stdlib exact orientation & Coxeter verifier.
- `lean/SchubertSandwichSharpPHardness.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
