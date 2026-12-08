# Spectral circles for strongly continuous semigroups on Banach spaces (`arXiv:2612.11054`)

- **Cycle:** `#1917` | **Contrib:** `#18428` | **Sweep:** `#19924`
- **Opportunity ID:** `OPP-2026-12-08-19954`
- **Domain:** `Operator Semigroups & Spectral Theory (math.FA)`
- **Python Verifier (`-W error`):** [`verify_spectral_circles_c0_semigroups.py`](./verify_spectral_circles_c0_semigroups.py) — `CHECKS=62`, `OVERALL: ALL PASS`, `CERT_SHA256=cab90eea520098d97f31fd5216452d7bec0276afa1017b392bae6fa62862b607`
- **Lean 4.36.0 Module:** [`lean/SpectralCirclesC0Semigroups.lean`](./lean/SpectralCirclesC0Semigroups.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Introduces spectral circles rho(T(t)) on Banach spaces to unify Gearhart-Pruss stability, boundedness, and almost periodicity of C_0-semigroups via resolvent commutators.

- Verified 62 exact-Q resolvent denominator positivity, dyadic radius multiplicativity, and commutator scaling checks
- Formalized 20 Init-only Lean 4.36.0 theorems for resolvent non-vanishing re^2 + im^2 > 0, dyadic semigroup scaling, and spectral dichotomy (ALL_ZERO_BAD)
