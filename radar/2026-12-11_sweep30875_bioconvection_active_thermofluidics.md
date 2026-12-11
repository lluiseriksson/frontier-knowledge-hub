# Sweep #30875 — Active thermofluidic transport driven by living microswimmers (`arXiv:2612.17251`, Cycle #3524)

- **Date:** 2026-12-11
- **Paper:** *Active thermofluidic transport driven by living microswimmers*, `arXiv:2612.17251` (`Biological Physics (physics.bio-ph); Fluid Dynamics (physics.flu-dyn)`)
- **Contribution:** [#27639 — `contributions/2026-12-11_bioconvection_active_thermofluidics/NOTE.md`](../contributions/2026-12-11_bioconvection_active_thermofluidics/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30335` | **Verifier SHA-256:** `549cfe42e86e1824bcafdad65774c76dcab8ebf417814b3ead06bfa42951cc05`
- **Verification:** **CLEAN PASS** — `python -W error verify_bioconvection_active_thermofluidics.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BioconvectionActiveThermofluidics.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q bio-thermofluidics suites confirming +31% avg / +60% local Nusselt gains, Rayleigh balance, and Pythagorean swimmer orientation normalization
- Formalized 20 Init-only Lean 4.36.0 theorems including avg_heat_transfer_boost_31_pct, nusselt_ratio_above_conduction, and upwelling_plus_downwelling_balance (ALL_ZERO_BAD)
