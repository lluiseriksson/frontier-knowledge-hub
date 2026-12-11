# Active thermofluidic transport driven by living microswimmers (`arXiv:2612.17251`)

- **Cycle:** `#3524` | **Contrib:** `#27639` | **Sweep:** `#30875`
- **Opportunity ID:** `OPP-2026-12-11-30335`
- **Domain:** `Biological Physics (physics.bio-ph); Fluid Dynamics (physics.flu-dyn)`
- **Python Verifier (`-W error`):** [`verify_bioconvection_active_thermofluidics.py`](./verify_bioconvection_active_thermofluidics.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=549cfe42e86e1824bcafdad65774c76dcab8ebf417814b3ead06bfa42951cc05`
- **Lean 4.36.0 Module:** [`BioconvectionActiveThermofluidics.lean`](./BioconvectionActiveThermofluidics.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies bioconvection thermofluidic transport bounds: spatial-average heat transfer enhancement up to +31% (131/100) and local upwelling Nusselt number boost up to +60% (160/100 = 8/5), thermal + bioconvective Rayleigh summation, and Fokker-Planck first-moment closure |<p>| <= 1.

- Verified 3 exact-Q bio-thermofluidics suites confirming +31% avg / +60% local Nusselt gains, Rayleigh balance, and Pythagorean swimmer orientation normalization
- Formalized 20 Init-only Lean 4.36.0 theorems including avg_heat_transfer_boost_31_pct, nusselt_ratio_above_conduction, and upwelling_plus_downwelling_balance (ALL_ZERO_BAD)
