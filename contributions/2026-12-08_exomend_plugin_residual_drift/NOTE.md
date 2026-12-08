# ExoMend: Plug-in Residual Correction for Irregular Time Series Forecasting with Exogenous Variables (`arXiv:2612.11406`)

- **Cycle:** `#2152` | **Contrib:** `#18818` | **Sweep:** `#20604`
- **Opportunity ID:** `OPP-2026-12-08-20634`
- **Domain:** `Irregular Time Series Forecasting & Plug-in Residual Optimization (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_exomend_plugin_residual_drift.py`](./verify_exomend_plugin_residual_drift.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=abac95670eba0a2dcea0f55e148175a785a76c8a520723468ad57ec09712f06d`
- **Lean 4.36.0 Module:** [`lean/ExomendPluginResidualDrift.lean`](./lean/ExomendPluginResidualDrift.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies additive plug-in forecast decomposition yhat = f + c + u and exponentially tilted group gradient sum identities.

- Verified 3 exact-Q group probability normalizations and weighted gradient identities across irregular windows
- Formalized 20 Init-only Lean 4.36.0 theorems including exoPred_comm_cu, exoGradNum_nonneg, and exoMass_ge_left (ALL_ZERO_BAD)
