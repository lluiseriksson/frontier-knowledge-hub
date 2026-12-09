# Worst-Case Performance Guarantees for Channel Gain Map Reconstruction: A Minimax Approach (`arXiv:2612.10560`)

- **Cycle:** `#2538` | **Contrib:** `#21428` | **Sweep:** `#23659`
- **Opportunity ID:** `OPP-2026-12-09-23564`
- **Domain:** `Signal Processing, Channel Gain Map Reconstruction & Minimax Estimation (eess.SP)`
- **Python Verifier (`-W error`):** [`verify_minimax_channel_gain_map.py`](./verify_minimax_channel_gain_map.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=710a041fc9365dd868299a5d1fd5589e39f4b7d39ad183bd8ea1335d66e7e1f0`
- **Lean 4.36.0 Module:** [`lean/MinimaxChannelGainMap.lean`](./lean/MinimaxChannelGainMap.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact L_inf midpoint minimax risk (h_hi - h_lo)/2 <= worst-case alt error, kappa condition ratio stability, and L_1 <= L_inf dominance.

- Verified 3 exact-Q minimax interval midpoint optimality, empirical kappa condition stability, and L_1/L_inf error hierarchy checks
- Formalized 20 Init-only Lean 4.36.0 theorems including minimax_midpoint_optimality, two_mid_err_nonneg, and path_loss_monotone (ALL_ZERO_BAD)
