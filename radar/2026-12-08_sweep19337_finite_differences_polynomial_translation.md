# Sweep #19337 — Finite Differences and Total Nonnegativity of Polynomial Translation (`arXiv:2612.11561`, Cycle #1775)

- **Date:** 2026-12-08
- **Paper:** *Finite Differences and Total Nonnegativity of Polynomial Translation*, `arXiv:2612.11561` (`Combinatorics & Matrix Positivity (math.CO)`)
- **Contribution:** [#17946 — `contributions/2026-12-08_finite_differences_polynomial_translation/NOTE.md`](../contributions/2026-12-08_finite_differences_polynomial_translation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19367` | **Verifier SHA-256:** `997e1c95057993974a39f2b1f5f0c98bcdd0b29bde4ffdb2eedbb70c1578752f`
- **Verification:** **CLEAN PASS** — `python -W error verify_finite_differences_polynomial_translation.py` -> `CHECKS=418`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FiniteDifferencesPolynomialTranslation.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact alternating finite differences (-1)^m Delta^m u_k(s), backward binomial inversion recovery a_k, sharp threshold ordering, and all minors of translation matrices U
- Formalized 20 Init-only Lean 4.36.0 theorems for Pascal index reversal, Bernstein weight nonnegativity, adjacent threshold bounds, and total nonnegativity order laws (ALL_ZERO_BAD)
