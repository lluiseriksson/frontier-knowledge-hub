# Sharp penalization for stochastic block model order estimation (`arXiv:2612.10641`)

- **Cycle:** `#2502` | **Contrib:** `#21007` | **Sweep:** `#23178`
- **Opportunity ID:** `OPP-2026-12-09-22704`
- **Domain:** `Stochastic Block Models, kBIC Order Estimation & Sharp Penalization (math.ST, math.PR)`
- **Python Verifier (`-W error`):** [`verify_sbm_sharp_penalization.py`](./verify_sbm_sharp_penalization.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=dc9dd670c64debe4b59af7c3ae7b178982ff966336b7bf750a6abb0866d99a1e`
- **Lean 4.36.0 Module:** [`lean/SbmSharpPenalization.lean`](./lean/SbmSharpPenalization.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies SBM block-pair conservation sum N_{ab} = n(n-1)/2, MLE frequency P_hat in [0,1], and sharp penalty increment i(i+2)+1 = (i+1)^2.

- Verified 3 exact-Q SBM pair-count conservation, MLE empirical edge frequency bounds, and sharp BIC penalty increment checks
- Formalized 20 Init-only Lean 4.36.0 theorems including two_pairs_split_id, pen_step_sq_identity, and kbic_likelihood_antitone (ALL_ZERO_BAD)
