# Sweep #19924 — Spectral circles for strongly continuous semigroups on Banach spaces (`arXiv:2612.11054`, Cycle #1917)

- **Date:** 2026-12-08
- **Paper:** *Spectral circles for strongly continuous semigroups on Banach spaces*, `arXiv:2612.11054` (`Operator Semigroups & Spectral Theory (math.FA)`)
- **Contribution:** [#18428 — `contributions/2026-12-08_spectral_circles_c0_semigroups/NOTE.md`](../contributions/2026-12-08_spectral_circles_c0_semigroups/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19954` | **Verifier SHA-256:** `cab90eea520098d97f31fd5216452d7bec0276afa1017b392bae6fa62862b607`
- **Verification:** **CLEAN PASS** — `python -W error verify_spectral_circles_c0_semigroups.py` -> `CHECKS=62`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SpectralCirclesC0Semigroups.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 62 exact-Q resolvent denominator positivity, dyadic radius multiplicativity, and commutator scaling checks
- Formalized 20 Init-only Lean 4.36.0 theorems for resolvent non-vanishing re^2 + im^2 > 0, dyadic semigroup scaling, and spectral dichotomy (ALL_ZERO_BAD)
