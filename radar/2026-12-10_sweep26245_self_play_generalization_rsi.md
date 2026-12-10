# Sweep #26245 — Making Self-Play Generalize for LLM Recursive Self-Improvement (`arXiv:2612.09570`, Cycle #2899)

- **Date:** 2026-12-10
- **Paper:** *Making Self-Play Generalize for LLM Recursive Self-Improvement*, `arXiv:2612.09570` (`Machine Learning & Recursive Self-Improvement (cs.LG)`)
- **Contribution:** [#23664 — `contributions/2026-12-10_self_play_generalization_rsi/NOTE.md`](../contributions/2026-12-10_self_play_generalization_rsi/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26150` | **Verifier SHA-256:** `e2afe655b46f9d107790b096b2b0d38acbec4610dd20d773ed4009f4cfb6b301`
- **Verification:** **CLEAN PASS** — `python -W error verify_self_play_rsi.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SelfPlayGeneralizationRSI.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering Bernoulli policy-gradient factorization, pass-rate reward symmetry, SNR_mean^2 vs SNR_top_s^2 crossover at M=4s, and zero-mean centering
- Formalized 20 Init-only Lean 4.36.0 theorems including bernoulli_var_peak_identity, mode_bias_abs_sq_symmetric, and snr_dilution_threshold_sq (ALL_ZERO_BAD)
