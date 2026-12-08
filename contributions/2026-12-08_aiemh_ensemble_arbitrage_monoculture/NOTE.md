# The AI Efficient Market Hypothesis: Ensemble Arbitrage and Model Monoculture (`arXiv:2612.11677`)

- **Cycle:** `#2015` | **Contrib:** `#18526` | **Sweep:** `#20022`
- **Opportunity ID:** `OPP-2026-12-08-20052`
- **Domain:** `AI Market Theory & Ensemble Monoculture (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_aiemh_ensemble_arbitrage_monoculture.py`](./verify_aiemh_ensemble_arbitrage_monoculture.py) — `CHECKS=155`, `OVERALL: ALL PASS`, `CERT_SHA256=9e43939fba955003099af090c155bd25da74ac7874a01eca05246a1b0199bf53`
- **Lean 4.36.0 Module:** [`lean/AiemhEnsembleArbitrageMonoculture.lean`](./lean/AiemhEnsembleArbitrageMonoculture.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Goel et al. unanimous-correction vs weighted plurality dominance, shared-failure error concentration Pr(E_h \ E_cap) >= (1/2)Pr(E_cup \ E_cap), and K/(K-1) hard-core mass.

- Verified 155 exact-Q error spread, pairwise agreement lower bound R(B)/3, unanimous-plurality dominance, and K/(K-1) hard-core weightings
- Formalized 20 Init-only Lean 4.36.0 theorems including errorSpread_bound_nonneg, hardCoreMassNum_identity, and hardCoreMassNum_pos (ALL_ZERO_BAD)
