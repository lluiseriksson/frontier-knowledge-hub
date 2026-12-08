# Sweep #20684 — Compact-support reciprocal-space measures from a d-deformed uncertainty principle: finite van Hove cusps at fixed band structure (`arXiv:2612.11210`, Cycle #2232)

- **Date:** 2026-12-08
- **Paper:** *Compact-support reciprocal-space measures from a d-deformed uncertainty principle: finite van Hove cusps at fixed band structure*, `arXiv:2612.11210` (`Deformed Exponentials & Reciprocal-Space DOS Measures (cond-mat.mtrl-sci)`)
- **Contribution:** [#18898 — `contributions/2026-12-08_tsallis_deformed_exp_bounds/NOTE.md`](../contributions/2026-12-08_tsallis_deformed_exp_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20714` | **Verifier SHA-256:** `5d64cbbc0ca4c55aaf9f4a6d60f35c8a53a66338471e9712758b9d750aab73d8`
- **Verification:** **CLEAN PASS** — `python -W error verify_tsallis_deformed_exp_bounds.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TsallisDeformedExpBounds.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q deformed Brillouin-zone weights confirming compact-support cutoff vanishing at d*q = -1
- Formalized 20 Init-only Lean 4.36.0 theorems including expBase_nonneg, bernoulli_ineq, and dosDeformed_le_g0 (ALL_ZERO_BAD)
