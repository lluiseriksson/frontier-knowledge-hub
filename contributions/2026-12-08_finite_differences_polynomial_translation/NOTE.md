# Finite Differences and Total Nonnegativity of Polynomial Translation (`arXiv:2612.11561`)

- **Cycle:** `#1775` | **Contrib:** `#17946` | **Sweep:** `#19337`
- **Opportunity ID:** `OPP-2026-12-08-19367`
- **Domain:** `Combinatorics & Matrix Positivity (math.CO)`
- **Python Verifier (`-W error`):** [`verify_finite_differences_polynomial_translation.py`](./verify_finite_differences_polynomial_translation.py) — `CHECKS=418`, `OVERALL: ALL PASS`, `CERT_SHA256=997e1c95057993974a39f2b1f5f0c98bcdd0b29bde4ffdb2eedbb70c1578752f`
- **Lean 4.36.0 Module:** [`lean/FiniteDifferencesPolynomialTranslation.lean`](./lean/FiniteDifferencesPolynomialTranslation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves complete monotonicity (-1)^m Delta^m u_k(s) >= 0, binomial inversion recovery, sharp thresholds s^{l-k} >= C(n,l)/C(n,k), and support-driven minor positivity criteria det U[I,J] > 0.

- Verified exact alternating finite differences (-1)^m Delta^m u_k(s), backward binomial inversion recovery a_k, sharp threshold ordering, and all minors of translation matrices U
- Formalized 20 Init-only Lean 4.36.0 theorems for Pascal index reversal, Bernstein weight nonnegativity, adjacent threshold bounds, and total nonnegativity order laws (ALL_ZERO_BAD)
