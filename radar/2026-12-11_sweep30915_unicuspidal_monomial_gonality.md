# Sweep #30915 — On the gonality of unicuspidal monomial curves (`arXiv:2612.17202`, Cycle #3564)

- **Date:** 2026-12-11
- **Paper:** *On the gonality of unicuspidal monomial curves*, `arXiv:2612.17202` (`Algebraic Geometry (math.AG); Commutative Algebra (math.AC)`)
- **Contribution:** [#27679 — `contributions/2026-12-11_unicuspidal_monomial_gonality/NOTE.md`](../contributions/2026-12-11_unicuspidal_monomial_gonality/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30375` | **Verifier SHA-256:** `e0a974d14946d321cde946e3446c8431cd4a80d6d8ee7d2de5ca5b258b901739`
- **Verification:** **CLEAN PASS** — `python -W error verify_unicuspidal_monomial_gonality.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true UnicuspidalMonomialGonality.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact combinatorial-algebraic suites computing exact Frobenius conductors, consecutive gap-block counts, and gon(C) <= n + 1 separations
- Formalized 20 Init-only Lean 4.36.0 theorems including gonality_degree_formula_ge_rank, symmetric_semigroup_conductor_eq_two_genus, and strictly_below_both_bounds (ALL_ZERO_BAD)
