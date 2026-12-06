# Sweep #11440 — The Real Cycle Class Isomorphism for Smooth Linear Schemes via Rost-Schmid Complexes (`arXiv:2511.02549`, Cycle #998)

- **Date:** 2026-12-06
- **Paper:** *The real cycle class isomorphism for linear schemes*, `arXiv:2511.02549` (`Real Algebraic Geometry, Motivic Cohomology & Witt Sheaves`)
- **Contribution:** [#10778 — `contributions/2026-12-06_hennig_real_cycle_class_linear_schemes/NOTE.md`](../contributions/2026-12-06_hennig_real_cycle_class_linear_schemes/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11470` | **Lemma ID:** `LEM-2026-12-06-333316357`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_hennig_real_cycle_class_linear_schemes.py`, `-W error`, 366 checks) + Lean 4.36.0 (`HennigRealCycleClassLinearSchemes.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `70bb2eb30985151a733bc45453a79bbd0c6bfca39fdc012f4ce9029fdac4f694`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Linear Scheme Range Isomorphism (Theorem 4.x): proves H^i(X, I^j(L)) ~ H^i_sing(X(R), Z(L)) for j >= i + n, unifying Jacobson (general) and cellular (n=0).
- Sharpness of Lerbet's Conjecture (Section 5): proves the cokernel exponent bound on P^c_R x G_m^{d-c} cannot be improved.
