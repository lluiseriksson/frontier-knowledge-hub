# Sweep #27758 — Nonintegral Critical Exponents of Graphs: Five Vertices, Theta Graphs, and Triangle-Free Counterexamples (`arXiv:2612.09089`, Cycle #3077)

- **Date:** 2026-12-10
- **Paper:** *Nonintegral Critical Exponents of Graphs: Five Vertices, Theta Graphs, and Triangle-Free Counterexamples*, `arXiv:2612.09089` (`Combinatorics & Classical Analysis (math.CO; math.CA)`)
- **Contribution:** [#24967 — `contributions/2026-12-10_graph_critical_exp/NOTE.md`](../contributions/2026-12-10_graph_critical_exp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27663` | **Verifier SHA-256:** `5946b01816d280c17afc1f3736d0a15ea19e4a6384ddbcd9a7083cbe7336add5`
- **Verification:** **CLEAN PASS** — `python -W error verify_graph_critical_exp.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GraphCriticalExponents.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Hadamard-power and minor-determinant PSD suites confirming K_2..K_5 chordal bounds, 3x3 Toeplitz entrywise powers, and 2x2 Schur product positivity
- Formalized 20 Init-only Lean 4.36.0 theorems including schur_product_2x2_psd, chordal_sandwich_bounds, and norm_domination_square (ALL_ZERO_BAD)
