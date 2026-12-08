# Sweep #20589 — A hierarchical linearised Riemann solver for the shallow-water-Exner equations (`arXiv:2612.11443`, Cycle #2137)

- **Date:** 2026-12-08
- **Paper:** *A hierarchical linearised Riemann solver for the shallow-water-Exner equations*, `arXiv:2612.11443` (`Shallow-Water-Exner Riemann Solvers & Conservation (physics.flu-dyn)`)
- **Contribution:** [#18803 — `contributions/2026-12-08_exner_riemann_path_fluctuation/NOTE.md`](../contributions/2026-12-08_exner_riemann_path_fluctuation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20619` | **Verifier SHA-256:** `be7e77c3181ca590ee6c5cc011625ca22230bed6b74733a9c4dd692ef62248cd`
- **Verification:** **CLEAN PASS** — `python -W error verify_exner_riemann_path_fluctuation.py` -> `CHECKS=5`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ExnerRiemannPathFluctuation.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 5 exact-Q fluctuation splitting balances, fixed-bed cubic wave roots, and positive CFL step bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including flux_sum_conserve, charPolyFixed_pos_wave, and charPolyFixed_neg_wave (ALL_ZERO_BAD)
