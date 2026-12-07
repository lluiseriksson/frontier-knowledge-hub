# Sweep #14836 — PBW & Koszul Duality Homotopy (`arXiv:2405.14798`, Cycle #1279)

- **Date:** 2026-12-07
- **Paper:** *Koszul duality and the Poincare-Birkhoff-Witt theorem*, `arXiv:2405.14798` (`math.KT`)
- **Contribution:** [#13873 — `contributions/2026-12-07_getzler_koszul_duality_pbw_homotopy/NOTE.md`](../contributions/2026-12-07_getzler_koszul_duality_pbw_homotopy/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-14866` | **Lemma ID:** `LEM-2026-12-07-333316638`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`465/465` exact Fraction bar complex dWL & 5 HPT contraction checks, SHA-256 `a092326e...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `a092326e`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Implemented full graded bar differential, signed shuffle product, Euler weight rho, tau, lambda, xi, and explicit h_k over exact Q (Fraction) across 155+ bar basis vectors up to degree 5.
Verified all dWL commutator identities ([delta,xi]=rho-lambda, [delta,lambda]=[xi,lambda]=0), descending-factorial minimal polynomial (lambda_k)_k = k! p_k, and all 5 HPT contraction axioms.
Formalized 20 zero-axiom Lean 4.36.0 theorems for descending factorial roots, Getzler eigenvalue shifts, HPT idempotents, perturbation inversion, and rising-factorial positivity.
