# Sweep #19902 — Comparison for degenerate Hamilton-Jacobi-Bellman equations with weighted relaxed boundary conditions (`arXiv:2612.11163`, Cycle #1895)

- **Date:** 2026-12-08
- **Paper:** *Comparison for degenerate Hamilton-Jacobi-Bellman equations with weighted relaxed boundary conditions*, `arXiv:2612.11163` (`Viscosity Solutions & Degenerate PDEs (math.AP)`)
- **Contribution:** [#18406 — `contributions/2026-12-08_hjb_weighted_relaxed_comparison/NOTE.md`](../contributions/2026-12-08_hjb_weighted_relaxed_comparison/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19932` | **Verifier SHA-256:** `fd941417f640431a4eeab8ea623d25610d8a72b8923c7ed860d41c709a022dee`
- **Verification:** **CLEAN PASS** — `python -W error verify_hjb_weighted_relaxed_comparison.py` -> `CHECKS=413`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HjbWeightedRelaxedComparison.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q degenerate exponent gaps alpha > beta + 1, boundary operator reflection G(0,p,-q) = G(0,p,q) <= p, Lipschitz modulus B_0, and F_bc = r + p - 1 equilibrium
- Formalized 20 Init-only Lean 4.36.0 theorems for symmetry |(-q)| = |q|, monotonicity in p and boundary slope shifts, and strict degeneracy separation (ALL_ZERO_BAD)
