# Equilibrium shapes of travelling ice scallops: a periodic Riemann--Hilbert theory (`arXiv:2612.10278`)

- **Cycle:** `#2631` | **Contrib:** `#21866` | **Sweep:** `#24197`
- **Opportunity ID:** `OPP-2026-12-09-24102`
- **Domain:** `Fluid Dynamics, Moving-Boundary Stefan Flows (physics.flu-dyn)`
- **Python Verifier (`-W error`):** [`verify_ice_scallop_stefan_balance.py`](./verify_ice_scallop_stefan_balance.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=49186e5534c94a3bedc71076c3434f6d615fdc771f8779cbe258c2a76db9243f`
- **Lean 4.36.0 Module:** [`lean/IceScallopStefanBalance.lean`](./lean/IceScallopStefanBalance.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies kinematic melt-speed ratio mu = V/c, lee/rise Stefan flux balance q_t*M_lee + (1-q_t)*M_rise = 1, and Lee-vs-Rise asymmetry.

- Verified 3 exact-Q kinematic melt-flux conservation, lee/rise mean brackets (M_lee = 11/16 < 1 < M_rise = 21/16), and face area balance checks
- Formalized 20 Init-only Lean 4.36.0 theorems including stefan_global_conservation, lee_below_mean_rise_above, and scallop_crest_excess_identity (ALL_ZERO_BAD)
