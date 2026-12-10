# Making Self-Play Generalize for LLM Recursive Self-Improvement (`arXiv:2612.09570`)

- **Cycle:** `#2899` | **Contrib:** `#23664` | **Sweep:** `#26245`
- **Opportunity ID:** `OPP-2026-12-10-26150`
- **Domain:** `Machine Learning & Recursive Self-Improvement (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_self_play_rsi.py`](./verify_self_play_rsi.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e2afe655b46f9d107790b096b2b0d38acbec4610dd20d773ed4009f4cfb6b301`
- **Lean 4.36.0 Module:** [`SelfPlayGeneralizationRSI.lean`](./SelfPlayGeneralizationRSI.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies REINFORCE Bernoulli directional blindness p*(1-p) <= 1/4 factorization, pass-rate mirror symmetry R_pass(p) = R_pass(1-p), sparse-transfer SNR dilution crossover at M > 4*s, and MeanTop batch centering.

- Verified 3 exact-Q suites covering Bernoulli policy-gradient factorization, pass-rate reward symmetry, SNR_mean^2 vs SNR_top_s^2 crossover at M=4s, and zero-mean centering
- Formalized 20 Init-only Lean 4.36.0 theorems including bernoulli_var_peak_identity, mode_bias_abs_sq_symmetric, and snr_dilution_threshold_sq (ALL_ZERO_BAD)
