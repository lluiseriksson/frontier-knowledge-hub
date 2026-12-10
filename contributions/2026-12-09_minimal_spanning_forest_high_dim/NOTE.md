# The minimal spanning forest is disconnected in high dimensions (`arXiv:2612.09960`)

- **Cycle:** `#2756` | **Contrib:** `#22776` | **Sweep:** `#25212`
- **Opportunity ID:** `OPP-2026-12-09-25117`
- **Domain:** `Probability Theory, High-Dimensional Minimal Spanning Forests (math.PR)`
- **Python Verifier (`-W error`):** [`verify_msf_high_dim.py`](./verify_msf_high_dim.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=8d2f4ad69b6ce9b99d14449b1cd21d347ca378e36a8266dbf803998d339f4bc`
- **Lean 4.36.0 Module:** [`lean/MinimalSpanningForestHighDim.lean`](./lean/MinimalSpanningForestHighDim.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies critical percolation/Green/MSF exponent ladder (2-d, 4-d, 6-d), discrete kernel convolution bounds, and subcritical arm decay for d >= 11.

- Verified 3 exact-Q suites covering d in {7,11,12} exponent hierarchies, discrete convolution ratios, and rational arm bounds ['1/10','1/80','1/832']
- Formalized 20 Init-only Lean 4.36.0 theorems including msfTreeExp_eq_mf_plus_4, kernelDecayPow_conv_balance, and d_ge_11_msf_gap_ge_5 (ALL_ZERO_BAD)
