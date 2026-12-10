# Sweep #26786 — Phase Transitions in Maximum Weighted Spectral Spread (`arXiv:2612.09339`, Cycle #2995)

- **Date:** 2026-12-10
- **Paper:** *Phase Transitions in Maximum Weighted Spectral Spread*, `arXiv:2612.09339` (`Combinatorics & Spectral Graph Theory (math.CO)`)
- **Contribution:** [#24140 — `contributions/2026-12-10_weighted_spectral_spread/NOTE.md`](../contributions/2026-12-10_weighted_spectral_spread/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26691` | **Verifier SHA-256:** `748f30713ff4376800db5505f1f1d3f2eb8d7ce2b1959509cbe03b9bdb6195af`
- **Verification:** **CLEAN PASS** — `python -W error verify_weighted_spread.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true WeightedSpectralSpread.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering bipartite spread bounds, split/balanced graphon phase curves S(s) and G(s), and smooth domain N(k,u) evaluations
- Formalized 20 Init-only Lean 4.36.0 theorems including bipartite_spread_invariant, phase_convex_combo_bounds, and phase_convex_monotone_s (ALL_ZERO_BAD)
