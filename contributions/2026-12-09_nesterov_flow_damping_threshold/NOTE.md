# The Sharp Damping Threshold for Point Convergence of Nesterov Flow (`arXiv:2612.10225`)

- **Cycle:** `#2648` | **Contrib:** `#21883` | **Sweep:** `#24214`
- **Opportunity ID:** `OPP-2026-12-09-24119`
- **Domain:** `Optimization and Control & Machine Learning (math.OC, cs.LG, stat.ML)`
- **Python Verifier (`-W error`):** [`verify_nesterov_flow_damping_threshold.py`](./verify_nesterov_flow_damping_threshold.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=4d605de797667a058d4fb0b5eaa58410a50ecd5b0cafa3b06b13f82a309f33b8`
- **Lean 4.36.0 Module:** [`lean/NesterovFlowDampingThreshold.lean`](./lean/NesterovFlowDampingThreshold.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Nesterov critical exponent alpha_p = 1 + 2/p in [2, 3), subcritical threshold witnesses p = 4/(1+alpha) in (1, 2), and smooth bump mirror symmetry.

- Verified 3 exact-Q critical exponent alpha_p bounds, constructive witness p in (1, 2) above arbitrary 0 < alpha < 3, and bump symmetry eta(r)+eta(3/2-r)=1 checks
- Formalized 20 Init-only Lean 4.36.0 theorems including alpha_three_gap_closed_form, witness_p_above_one, and witness_alpha_match (ALL_ZERO_BAD)
