# Sweep #30933 — Gap Sets for the Spectra of Regular Graphs and Expanders (`arXiv:2612.17153`, Cycle #3582)

- **Date:** 2026-12-11
- **Paper:** *Gap Sets for the Spectra of Regular Graphs and Expanders*, `arXiv:2612.17153` (`Combinatorics (math.CO)`)
- **Contribution:** [#27697 — `contributions/2026-12-11_regular_graph_expander_gaps/NOTE.md`](../contributions/2026-12-11_regular_graph_expander_gaps/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30393` | **Verifier SHA-256:** `a9c5d6313bd190a9c7f41501a28fc62ddfe2a52cbb9b1f0c19bd869e9e85e072`
- **Verification:** **CLEAN PASS** — `python -W error verify_regular_graph_expander_gaps.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RegularGraphExpanderGaps.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q spectral-graph suites confirming Cheeger expansion preservation under vertex-gadget replacement, gadget size order for 8 <= d <= 35, and 2-family cover at d >= 36
- Formalized 20 Init-only Lean 4.36.0 theorems including gadget_sizes_ordered_d_ge_8, cheeger_bound_denom_monotone, and ramanujan_bulk_exact_d5 (ALL_ZERO_BAD)
