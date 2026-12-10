# Distribution-flow dependent BSDEs (`arXiv:2612.09720`)

- **Cycle:** `#2841` | **Contrib:** `#23231` | **Sweep:** `#25742`
- **Opportunity ID:** `OPP-2026-12-10-25647`
- **Domain:** `Stochastic Analysis & McKean-Vlasov BSDEs, Distribution-Flow BSDEs (math.PR)`
- **Python Verifier (`-W error`):** [`verify_distribution_flow_bsdes.py`](./verify_distribution_flow_bsdes.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6a69f80d7382e501ba35f5a79c4248fc71a32b4ee7254e067189ad803d000485`
- **Lean 4.36.0 Module:** [`DistributionFlowBSDEs.lean`](./DistributionFlowBSDEs.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies normalized Wasserstein C_{P_2} dominance d^2 <= W_2^2, exact Young-Ito (1/2) energy dissipation square completion, and Picard partial contraction sum 364/243.

- Verified 3 exact-Q suites covering C_{P_2} denominator domination, Ito-Young 1/2 dissipation completion, and discrete Gronwall/Picard geometric decay
- Formalized 20 Init-only Lean 4.36.0 theorems including cp2_sup_bounded_by_w2_sq, young_half_ito_identity, and picard_telescoping_sum (ALL_ZERO_BAD)
