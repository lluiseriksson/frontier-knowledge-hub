# Comparison for degenerate Hamilton-Jacobi-Bellman equations with weighted relaxed boundary conditions (`arXiv:2612.11163`)

- **Cycle:** `#1895` | **Contrib:** `#18406` | **Sweep:** `#19902`
- **Opportunity ID:** `OPP-2026-12-08-19932`
- **Domain:** `Viscosity Solutions & Degenerate PDEs (math.AP)`
- **Python Verifier (`-W error`):** [`verify_hjb_weighted_relaxed_comparison.py`](./verify_hjb_weighted_relaxed_comparison.py) — `CHECKS=413`, `OVERALL: ALL PASS`, `CERT_SHA256=fd941417f640431a4eeab8ea623d25610d8a72b8923c7ed860d41c709a022dee`
- **Lean 4.36.0 Module:** [`lean/HjbWeightedRelaxedComparison.lean`](./lean/HjbWeightedRelaxedComparison.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Establishes comparison and uniqueness for degenerate HJB equations under weighted relaxed boundary conditions via continuous limit operator G(0,p,q,X) = p - B_0|q| and 0 < beta < 1 < alpha - beta counterexamples.

- Verified exact Q degenerate exponent gaps alpha > beta + 1, boundary operator reflection G(0,p,-q) = G(0,p,q) <= p, Lipschitz modulus B_0, and F_bc = r + p - 1 equilibrium
- Formalized 20 Init-only Lean 4.36.0 theorems for symmetry |(-q)| = |q|, monotonicity in p and boundary slope shifts, and strict degeneracy separation (ALL_ZERO_BAD)
