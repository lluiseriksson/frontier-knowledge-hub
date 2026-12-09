# Robust Experimental Design Should Target Actions, Not Uncertainty (`arXiv:2612.11038`)

- **Cycle:** `#2311` | **Contrib:** `#19657` | **Sweep:** `#21653`
- **Opportunity ID:** `OPP-2026-12-09-21683`
- **Domain:** `Bayesian Experimental Design & Decision Risk (stat.ML, cs.LG)`
- **Python Verifier (`-W error`):** [`verify_action_design_evsi_concavity.py`](./verify_action_design_evsi_concavity.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e1ee65b3619c2ac255cf04fd51542a850fcdf173fdd7862a2981b1f91d4a82b4`
- **Lean 4.36.0 Module:** [`lean/ActionDesignEvsiConcavity.lean`](./lean/ActionDesignEvsiConcavity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Bayes action risk infimum concavity min_{a} E[L] >= E[min_{a} L] and nonnegativity of Expected Value of Sample Information (EVSI).

- Verified 3 exact-Q experimental design risk comparisons establishing EVSI = prior_risk - post_risk >= 0
- Formalized 20 Init-only Lean 4.36.0 theorems including expLoss2_inf_concavity, evsiGap_nonneg, and bayes_inf_superadd (ALL_ZERO_BAD)
