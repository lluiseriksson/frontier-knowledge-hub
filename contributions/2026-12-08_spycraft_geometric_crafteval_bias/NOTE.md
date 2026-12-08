# SpyCraft: Learning Image Retouching Agents through Asymmetric-Information Self-Play (`arXiv:2612.11545`)

- **Cycle:** `#2048` | **Contrib:** `#18559` | **Sweep:** `#20055`
- **Opportunity ID:** `OPP-2026-12-08-20085`
- **Domain:** `Asymmetric Self-Play & Unbiased EMA Baselines (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_spycraft_geometric_crafteval_bias.py`](./verify_spycraft_geometric_crafteval_bias.py) — `CHECKS=35`, `OVERALL: ALL PASS`, `CERT_SHA256=e8e1effd3fa735373c532e4c72ea8c5083608735aa4e8c387a12196252c86715`
- **Lean 4.36.0 Module:** [`lean/SpycraftGeometricCraftevalBias.lean`](./lean/SpycraftGeometricCraftevalBias.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact EMA zero-initialization debiasing b^{(t)}/(1 - lambda^t) = R on stationary rewards and CraftEval 4-way AM-GM bounds.

- Verified 35 exact-Q EMA debiasing identities across step horizons, convex hull bounds, and 4-metric CraftEval AM-GM inequalities
- Formalized 20 Init-only Lean 4.36.0 theorems including emaUpdate_stationary, ema_weight_complement_one, and ema_diag_preserve (ALL_ZERO_BAD)
