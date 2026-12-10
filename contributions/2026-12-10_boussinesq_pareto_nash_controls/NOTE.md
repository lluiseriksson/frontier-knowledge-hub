# On Pareto and Nash equilibria for Boussinesq fluids governed by multiplicative controls (`arXiv:2612.08343`)

- **Cycle:** `#3343` | **Contrib:** `#25928` | **Sweep:** `#28914`
- **Opportunity ID:** `OPP-2026-12-10-28819`
- **Domain:** `Optimization and Control / Analysis of PDEs (math.OC; math.AP)`
- **Python Verifier (`-W error`):** [`verify_boussinesq_pareto_nash_controls.py`](./verify_boussinesq_pareto_nash_controls.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=4ac9cc3a7fd4ad7fe2d7efedc12906cd2b4bcd2ae385f29544ff5f708b478be4`
- **Lean 4.36.0 Module:** [`BoussinesqParetoNashControls.lean`](./BoussinesqParetoNashControls.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact rational 2-player multiplicative control game showing equal-weight Pareto welfare 1 < Nash welfare 10/9 (D_i J_i = 0 vs sum lam_i D_j J_i = 0), zero-mean pressure normalization, and Gateaux convex perturbation 7/12 (thm:GateauxDerivative).

- Verified 3 exact-Q PDE-game suites confirming Pareto welfare dominance 1 < 10/9 over Nash equilibrium, zero-mean pressure projection, and Gateaux bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including pareto_welfare_dominates_nash, gateaux_convex_interp_lower, and boussinesq_apriori_energy (ALL_ZERO_BAD)
