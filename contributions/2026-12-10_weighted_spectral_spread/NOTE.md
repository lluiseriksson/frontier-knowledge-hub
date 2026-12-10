# Phase Transitions in Maximum Weighted Spectral Spread (`arXiv:2612.09339`)

- **Cycle:** `#2995` | **Contrib:** `#24140` | **Sweep:** `#26786`
- **Opportunity ID:** `OPP-2026-12-10-26691`
- **Domain:** `Combinatorics & Spectral Graph Theory (math.CO)`
- **Python Verifier (`-W error`):** [`verify_weighted_spread.py`](./verify_weighted_spread.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=748f30713ff4376800db5505f1f1d3f2eb8d7ce2b1959509cbe03b9bdb6195af`
- **Lean 4.36.0 Module:** [`WeightedSpectralSpread.lean`](./WeightedSpectralSpread.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies weighted spectral spread normalization eq:weights-normalized, bipartite complete K_{n/2,n/2} threshold s*lam1 - (1-s)*lam_n <= n/2 thm:bipartite, algebraic roots for S(s) & G(s) eq:main-phase-value, and feasible domain eq:domain-N.

- Verified 3 exact-Q suites covering bipartite spread bounds, split/balanced graphon phase curves S(s) and G(s), and smooth domain N(k,u) evaluations
- Formalized 20 Init-only Lean 4.36.0 theorems including bipartite_spread_invariant, phase_convex_combo_bounds, and phase_convex_monotone_s (ALL_ZERO_BAD)
