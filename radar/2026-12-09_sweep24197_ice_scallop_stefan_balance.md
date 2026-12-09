# Sweep #24197 — Equilibrium shapes of travelling ice scallops: a periodic Riemann--Hilbert theory (`arXiv:2612.10278`, Cycle #2631)

- **Date:** 2026-12-09
- **Paper:** *Equilibrium shapes of travelling ice scallops: a periodic Riemann--Hilbert theory*, `arXiv:2612.10278` (`Fluid Dynamics, Moving-Boundary Stefan Flows (physics.flu-dyn)`)
- **Contribution:** [#21866 — `contributions/2026-12-09_ice_scallop_stefan_balance/NOTE.md`](../contributions/2026-12-09_ice_scallop_stefan_balance/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24102` | **Verifier SHA-256:** `49186e5534c94a3bedc71076c3434f6d615fdc771f8779cbe258c2a76db9243f`
- **Verification:** **CLEAN PASS** — `python -W error verify_ice_scallop_stefan_balance.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true IceScallopStefanBalance.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q kinematic melt-flux conservation, lee/rise mean brackets (M_lee = 11/16 < 1 < M_rise = 21/16), and face area balance checks
- Formalized 20 Init-only Lean 4.36.0 theorems including stefan_global_conservation, lee_below_mean_rise_above, and scallop_crest_excess_identity (ALL_ZERO_BAD)
