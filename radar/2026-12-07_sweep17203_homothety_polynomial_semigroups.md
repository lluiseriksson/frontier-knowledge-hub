# Sweep #17203 — Homothety & Poly Semigroups (`arXiv:2612.06467`, Cycle #1421)

- **Date:** 2026-12-07
- **Paper:** *Semigroups of homotheties, monomials, and polynomials under composition*, `arXiv:2612.06467` (`math.NT, math.DS`)
- **Contribution:** [#16091 — `contributions/2026-12-07_homothety_polynomial_semigroups/NOTE.md`](../contributions/2026-12-07_homothety_polynomial_semigroups/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17233` | **Lemma ID:** `LEM-2026-12-07-333316780`
- **Verification:** **CLEAN PASS** — verify_homothety_polynomial_semigroups.py verified 14 distinct compositions of <2z^2+1, 4z^2+z> up to length 3, harmonic ratio bound, and A(2)*A(3) monomial exponents (SHA-256 `40425659e0bd7df6f9d441f279ff4aa4cab13f7d95b9cf69478537a33f72e1aa`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Formalized `harmonicBound_ge2` (`r1 + r2 <= r1 * r2` whenever `r1, r2 >= 2`), monomial composition associativity `compMonom_assoc`, and `rel_indep_example_2_4` in zero-axiom Lean 4.36.0.
- Verified all `14` composed words of `<2z^2 + 1, 4z^2 + z>` of length 1..3 are pairwise distinct polynomials (`rmk:intro+lt+free`).
- Verified commuting monomial exponent identities `5399` and `8999` realizing `A(2) * A(3)` (`rmk:intro+monomial+example`).
