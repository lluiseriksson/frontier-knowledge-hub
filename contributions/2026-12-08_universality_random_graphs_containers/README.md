# Universality for Random Graphs and Containers (`arXiv:2612.11595`)

Pure-stdlib exact rational verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of key bounds in the sparse universality/container paper (arXiv:2612.11595):

- Exact `m_2(H)` density formula and `K_r` identity `r(r-1)-2 = (r+1)(r-2)`.
- Strict superiority of the maximum-degree container threshold `n^{-(delta+2)/(2 delta - 1)}` over JKV's `n^{-(delta+1)/(2 delta - 1)}`.
- Tight degeneracy `d`-edge extremality `e(H) <= d v - d(d+1)/2` and `m_2(H) <= d` at `v >= d + 2`.
- Star-cover threshold separation `n - 1 < n(n-1)/2` for `n >= 4`.

## Files
- `verify_universality_random_graphs_containers.py` — pure-stdlib zero-float verifier.
- `lean/UniversalityRandomGraphsContainers.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
