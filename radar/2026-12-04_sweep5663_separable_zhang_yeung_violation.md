# Sweep #5663 — Separable Counterexample to Cadney-Linden-Winter (`arXiv:2612.06097`, Cycle #409)

- **Date:** 2026-12-04
- **Paper:** *Quantum entropies violate classical entropy inequalities without entanglement*, `arXiv:2612.06097` (`cs.IT`)
- **Contribution:** [#5499 — `contributions/2026-12-04_separable_zhang_yeung_violation/NOTE.md`](../contributions/2026-12-04_separable_zhang_yeung_violation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5688` | **Lemma ID:** `LEM-2026-12-04-333315769`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `f24b32be56163d0333b8b9acb3cdfad24e6f38c318b6d7ff34ebb29e673ed13f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified 5-party balance of Zhang-Yeung coefficients c_I across all parties A,B,C,D,Q and exact conditional independence A_|_C|B, D_|_C|B setting Z_Q(rho_0)=0.
Recomputed all 15 marginal qubit block variances a_I over exact Fraction from first principles, confirming Fanizza's table 21*a_I and exact negative sum 21*sum c_I*a_I = -1 < 0.
Verified exact 2x2 qubit density-matrix traces and O(eps^2) determinant ratios at eps in {1/10, 1/20, 1/50} plus 20 pure Lean 4.36.0 theorems (0 Classical.choice).
