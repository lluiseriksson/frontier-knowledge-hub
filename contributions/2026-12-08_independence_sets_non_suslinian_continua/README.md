# Independence Sets and Non-Suslinian Continua (`arXiv:2612.11424`)

Pure-stdlib exact combinatorial verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of doubled independence set hierarchies $|F_k| = 2^{k+2}$, $F_{k+1} = F_k \cup (F_k + q_k)$ with $q_k > \mathrm{diam}(F_k)$ (arXiv:2612.11424):

- Exact verification of explicit independence-set shift towers $F_k$, strict doubling $|F_{k+1}| = 2|F_k|$, pairwise shift disjointness $F_k \cap (F_k + q_k) = \emptyset$, and constructive pattern-avoidance labelings $s_N : F_N \to \{0,1\}$.

## Files
- `verify_independence_sets_non_suslinian_continua.py` — pure-stdlib zero-float independence hierarchy verifier.
- `lean/IndependenceSetsNonSuslinianContinua.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
