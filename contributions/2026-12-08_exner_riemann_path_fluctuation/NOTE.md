# A hierarchical linearised Riemann solver for the shallow-water-Exner equations (`arXiv:2612.11443`)

- **Cycle:** `#2137` | **Contrib:** `#18803` | **Sweep:** `#20589`
- **Opportunity ID:** `OPP-2026-12-08-20619`
- **Domain:** `Shallow-Water-Exner Riemann Solvers & Conservation (physics.flu-dyn)`
- **Python Verifier (`-W error`):** [`verify_exner_riemann_path_fluctuation.py`](./verify_exner_riemann_path_fluctuation.py) — `CHECKS=5`, `OVERALL: ALL PASS`, `CERT_SHA256=be7e77c3181ca590ee6c5cc011625ca22230bed6b74733a9c4dd692ef62248cd`
- **Lean 4.36.0 Module:** [`lean/ExnerRiemannPathFluctuation.lean`](./lean/ExnerRiemannPathFluctuation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies DOT path-conservative fluctuation splitting D^- + D^+ = D_total, jump dissipation D^+ - D^- = |A| dQ, and exact wave roots {0, u-c, u+c}.

- Verified 5 exact-Q fluctuation splitting balances, fixed-bed cubic wave roots, and positive CFL step bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including flux_sum_conserve, charPolyFixed_pos_wave, and charPolyFixed_neg_wave (ALL_ZERO_BAD)
