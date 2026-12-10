# Sweep #25212 — The minimal spanning forest is disconnected in high dimensions (`arXiv:2612.09960`, Cycle #2756)

- **Date:** 2026-12-09
- **Paper:** *The minimal spanning forest is disconnected in high dimensions*, `arXiv:2612.09960` (`Probability Theory, High-Dimensional Minimal Spanning Forests (math.PR)`)
- **Contribution:** [#22776 — `contributions/2026-12-09_minimal_spanning_forest_high_dim/NOTE.md`](../contributions/2026-12-09_minimal_spanning_forest_high_dim/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25117` | **Verifier SHA-256:** `8d2f4ad69b6ce9b99d14449b1cd21d347ca378e36a8266dbf803998d339f4bc`
- **Verification:** **CLEAN PASS** — `python -W error verify_msf_high_dim.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MinimalSpanningForestHighDim.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering d in {7,11,12} exponent hierarchies, discrete convolution ratios, and rational arm bounds ['1/10','1/80','1/832']
- Formalized 20 Init-only Lean 4.36.0 theorems including msfTreeExp_eq_mf_plus_4, kernelDecayPow_conv_balance, and d_ge_11_msf_gap_ge_5 (ALL_ZERO_BAD)
