# Stable Homology of Aut(F_n) with Jacobi Diagram Coefficients (`arXiv:2612.11512`)

Pure-stdlib exact degree/bidegree verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of stable twisted homology of $\mathrm{Aut}(F_n)$ with coefficients in Jacobi diagrams $A_d(n)$ (arXiv:2612.11512):

- Vanishing bounds $0 \le i \le 2$ and $i \ge 2d + 1$ via Djament's $\mathrm{Tor}_r^{\mathbf{gr}}(G, \Lambda^t \mathfrak{a})$ isomorphism ($r + t = i$).
- Explicit non-surjectivity separation at bidegree $(5, 3)$: $\mathrm{Sym}^{>0}(V)_{5,3} = 0$ vs $\varinjlim_n H_5(\mathrm{Aut}(F_n), A_3(n)) \cong k$.

## Files
- `verify_stable_homology_aut_fn_jacobi.py` — pure-stdlib exact homology table & Jacobi degree verifier.
- `lean/StableHomologyAutFnJacobi.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
