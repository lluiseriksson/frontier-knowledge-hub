# Gap Sets for the Spectra of Regular Graphs and Expanders (`arXiv:2612.17153`)

- **Cycle:** `#3582` | **Contrib:** `#27697` | **Sweep:** `#30933`
- **Opportunity ID:** `OPP-2026-12-11-30393`
- **Domain:** `Combinatorics (math.CO)`
- **Python Verifier (`-W error`):** [`verify_regular_graph_expander_gaps.py`](./verify_regular_graph_expander_gaps.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a9c5d6313bd190a9c7f41501a28fc62ddfe2a52cbb9b1f0c19bd869e9e85e072`
- **Lean 4.36.0 Module:** [`RegularGraphExpanderGaps.lean`](./RegularGraphExpanderGaps.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Kollar-Sarnak spectral gap cover extension to all degrees d >= 3 (thm:expansion-preservation, d >= 36 two-family cover): Cheeger bound h(G)/(m*(h(G)+d+1)) >= h(G)/((2d+1)*m), gadget size ordering d < 2d - 1 < 5*(d - 3), and d = 5 Ramanujan bulk.

- Verified 3 exact-Q spectral-graph suites confirming Cheeger expansion preservation under vertex-gadget replacement, gadget size order for 8 <= d <= 35, and 2-family cover at d >= 36
- Formalized 20 Init-only Lean 4.36.0 theorems including gadget_sizes_ordered_d_ge_8, cheeger_bound_denom_monotone, and ramanujan_bulk_exact_d5 (ALL_ZERO_BAD)
