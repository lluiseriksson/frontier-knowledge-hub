# Sweep #24215 — Explicit Delta(1232) excitation in inclusive electron-12C scattering (`arXiv:2612.10218`, Cycle #2649)

- **Date:** 2026-12-09
- **Paper:** *Explicit Delta(1232) excitation in inclusive electron-12C scattering*, `arXiv:2612.10218` (`Nuclear Theory, Electroweak Delta(1232) Form Factors (nucl-th)`)
- **Contribution:** [#21884 — `contributions/2026-12-09_delta1232_sachs_form_factor/NOTE.md`](../contributions/2026-12-09_delta1232_sachs_form_factor/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24120` | **Verifier SHA-256:** `dd16cc67910ada21205d0f919cf4fcc43a60f06940bff9758dfc7d2128570767`
- **Verification:** **CLEAN PASS** — `python -W error verify_delta1232_sachs_form_factor.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true Delta1232SachsFormFactor.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q N->Delta(1232) Sachs form-factor attenuation, inclusive QE+Delta+Int Rosenbluth additivity, and cubic denominator lower bound checks
- Formalized 20 Init-only Lean 4.36.0 theorems including mdd_linear_lower_bound, c4_c3_ratio_zero_residual, and rosenbluth_additive_decomp (ALL_ZERO_BAD)
