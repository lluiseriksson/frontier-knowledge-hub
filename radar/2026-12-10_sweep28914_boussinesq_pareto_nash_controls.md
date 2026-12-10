# Sweep #28914 — On Pareto and Nash equilibria for Boussinesq fluids governed by multiplicative controls (`arXiv:2612.08343`, Cycle #3343)

- **Date:** 2026-12-10
- **Paper:** *On Pareto and Nash equilibria for Boussinesq fluids governed by multiplicative controls*, `arXiv:2612.08343` (`Optimization and Control / Analysis of PDEs (math.OC; math.AP)`)
- **Contribution:** [#25928 — `contributions/2026-12-10_boussinesq_pareto_nash_controls/NOTE.md`](../contributions/2026-12-10_boussinesq_pareto_nash_controls/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28819` | **Verifier SHA-256:** `4ac9cc3a7fd4ad7fe2d7efedc12906cd2b4bcd2ae385f29544ff5f708b478be4`
- **Verification:** **CLEAN PASS** — `python -W error verify_boussinesq_pareto_nash_controls.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BoussinesqParetoNashControls.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q PDE-game suites confirming Pareto welfare dominance 1 < 10/9 over Nash equilibrium, zero-mean pressure projection, and Gateaux bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including pareto_welfare_dominates_nash, gateaux_convex_interp_lower, and boussinesq_apriori_energy (ALL_ZERO_BAD)
