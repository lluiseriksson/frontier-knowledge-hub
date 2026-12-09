# Survival, propagation, and herd immunity in Brownian SIR epidemics (`arXiv:2612.10581`)

- **Cycle:** `#2529` | **Contrib:** `#21419` | **Sweep:** `#23650`
- **Opportunity ID:** `OPP-2026-12-09-23555`
- **Domain:** `Brownian SIR Wavefronts, Survival Probability & Herd Immunity (math.PR, math-ph)`
- **Python Verifier (`-W error`):** [`verify_brownian_sir_herd_immunity.py`](./verify_brownian_sir_herd_immunity.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=fd01663d5fff5776e0136d50ad3d4561a45c91f39ef532fbc0358f2c15e1d5c3`
- **Lean 4.36.0 Module:** [`lean/BrownianSirHerdImmunity.lean`](./lean/BrownianSirHerdImmunity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies small-removal survival lower envelope 1 - delta <= Theta(alpha) <= 1, expanding annulus width (C - c)*t, and herd equilibrium.

- Verified 3 exact-Q small-removal survival threshold nesting, linear annulus width growth, and equilibrium compartment conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including wave_annulus_monotone_t, survival_antitone_delta, and sir_frac_ge_recovered (ALL_ZERO_BAD)
