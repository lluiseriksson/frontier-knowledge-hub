# Sweep #25742 — Distribution-flow dependent BSDEs (`arXiv:2612.09720`, Cycle #2841)

- **Date:** 2026-12-10
- **Paper:** *Distribution-flow dependent BSDEs*, `arXiv:2612.09720` (`Stochastic Analysis & McKean-Vlasov BSDEs, Distribution-Flow BSDEs (math.PR)`)
- **Contribution:** [#23231 — `contributions/2026-12-10_distribution_flow_bsdes/NOTE.md`](../contributions/2026-12-10_distribution_flow_bsdes/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25647` | **Verifier SHA-256:** `6a69f80d7382e501ba35f5a79c4248fc71a32b4ee7254e067189ad803d000485`
- **Verification:** **CLEAN PASS** — `python -W error verify_distribution_flow_bsdes.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DistributionFlowBSDEs.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering C_{P_2} denominator domination, Ito-Young 1/2 dissipation completion, and discrete Gronwall/Picard geometric decay
- Formalized 20 Init-only Lean 4.36.0 theorems including cp2_sup_bounded_by_w2_sq, young_half_ito_identity, and picard_telescoping_sum (ALL_ZERO_BAD)
