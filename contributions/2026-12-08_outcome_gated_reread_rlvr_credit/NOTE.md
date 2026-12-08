# Outcome-Gated Reread Credit: Zero-Hyperparameter Token-Level Credit Assignment for Grounded RLVR (`arXiv:2612.11646`)

- **Cycle:** `#2082` | **Contrib:** `#18748` | **Sweep:** `#20534`
- **Opportunity ID:** `OPP-2026-12-08-20564`
- **Domain:** `Token-Level RLVR Credit Assignment (cs.AI, cs.LG, cs.CL)`
- **Python Verifier (`-W error`):** [`verify_outcome_gated_reread_rlvr_credit.py`](./verify_outcome_gated_reread_rlvr_credit.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=8c5e6cd893436a55dd5ac7591844e3cca27479357a1130051913bc1cd2d5318f`
- **Lean 4.36.0 Module:** [`lean/OutcomeGatedRereadRlvrCredit.lean`](./lean/OutcomeGatedRereadRlvrCredit.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies centered token credit conservation sum w_it = T, bounds w_it in [0, 2], and exact directional gap alpha(1-alpha)(mu_E - mu_S).

- Verified 3 exact-Q token-probability rollouts proving sum w_{it}=T, w_{it} in [0, 2], and exact SNR gap alpha(1-alpha)Delta_p
- Formalized 20 Init-only Lean 4.36.0 theorems including sumWeights2_conservation, wScaled2_le_four_scale, and dirGap_antisymm (ALL_ZERO_BAD)
