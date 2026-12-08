# Edit Distance and Domination Within Weisfeiler–Leman Classes (`arXiv:2612.11574`)

Pure-stdlib exact graph-isomorphism/WL verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of $k$-WL graph equivalence gaps (arXiv:2612.11574):

- Explicit 16-vertex CFI parity-lift non-isomorphic pair on $K_4$ with identical 2-WL color partitions, isolated-vertex extensions, and clique blowups $G^{[2]}$.
- Domination gap separation $\gamma(G_n) = k+1$ vs $\gamma(H_n) \ge (1/k - o(1))\log_2 n$ and edit distance thresholds $\delta_{\mathrm{edit}} \ge (1/4 - \varepsilon) n^2 < \frac{1}{2}\binom{n}{2}$.

## Files
- `verify_edit_distance_domination_wl.py` — pure-stdlib exact CFI & 2-WL verifier.
- `lean/EditDistanceDominationWl.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
