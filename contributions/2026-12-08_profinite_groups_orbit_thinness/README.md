# Profinite Groups of Finite Probabilistic Virtual Rank and Automorphism Orbit Thinness (`arXiv:2612.11405`)

Pure-stdlib exact integer/combinatorial verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of Schreier rank spectra $I_{p,d} = \{1 + (d-1)p^m\}$, logarithmic rank subadditivity $\mathrm{lr}(G) \le \mathrm{lr}(G/N) + \mathrm{lr}(N)$, and $(k+1)$-$\mathrm{Aut}$-orbit thinness (arXiv:2612.11405):

- Exact verification of Schreier index formulas $1 + (d-1)p^m$, free pro-$p$ rank exclusion sets $k \notin I_{p,d}$, and subdirect equivalence partitions.

## Files
- `verify_profinite_groups_orbit_thinness.py` — pure-stdlib zero-float profinite rank & orbit-thinness verifier.
- `lean/ProfiniteGroupsOrbitThinness.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
