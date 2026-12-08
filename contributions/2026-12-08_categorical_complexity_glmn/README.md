# Categorical Complexity of Verma and Simple Modules in Category O for gl(m|n) (`arXiv:2612.11505`)

Pure-stdlib exact representation-theoretic combinatorics verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of Verma and simple categorical complexity over $\mathfrak{gl}(m|n)$ (arXiv:2612.11505):

- Verification of $c_{\mathcal{O}}(M(\lambda)) = k$, $c_{\mathcal{O}}(L(\lambda)) = 2k$, $c_{\mathfrak{n}}(L(\lambda)) = k$, and $\mathrm{Ext}^j$ polynomial growth degrees $k - 1$.
- Exact Weyl order $|S_m \times S_n| = m! n!$, exterior weight sums $\sum \binom{mn}{j} = 2^{mn}$, and twisting column upper bounds $|W| D + 1$.

## Files
- `verify_categorical_complexity_glmn.py` — pure-stdlib exact $\mathfrak{gl}(m|n)$ combinatorics verifier.
- `lean/CategoricalComplexityGlmn.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
