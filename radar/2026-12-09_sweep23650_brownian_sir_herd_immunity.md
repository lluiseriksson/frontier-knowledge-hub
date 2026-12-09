# Sweep #23650 — Survival, propagation, and herd immunity in Brownian SIR epidemics (`arXiv:2612.10581`, Cycle #2529)

- **Date:** 2026-12-09
- **Paper:** *Survival, propagation, and herd immunity in Brownian SIR epidemics*, `arXiv:2612.10581` (`Brownian SIR Wavefronts, Survival Probability & Herd Immunity (math.PR, math-ph)`)
- **Contribution:** [#21419 — `contributions/2026-12-09_brownian_sir_herd_immunity/NOTE.md`](../contributions/2026-12-09_brownian_sir_herd_immunity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23555` | **Verifier SHA-256:** `fd01663d5fff5776e0136d50ad3d4561a45c91f39ef532fbc0358f2c15e1d5c3`
- **Verification:** **CLEAN PASS** — `python -W error verify_brownian_sir_herd_immunity.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BrownianSirHerdImmunity.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q small-removal survival threshold nesting, linear annulus width growth, and equilibrium compartment conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including wave_annulus_monotone_t, survival_antitone_delta, and sir_frac_ge_recovered (ALL_ZERO_BAD)
