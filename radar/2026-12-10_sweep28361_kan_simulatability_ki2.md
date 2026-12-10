# Sweep #28361 — KI^2: Simulatability-Based Interpretability Indices for Kolmogorov-Arnold Networks (`arXiv:2612.08695`, Cycle #3235)

- **Date:** 2026-12-10
- **Paper:** *KI^2: Simulatability-Based Interpretability Indices for Kolmogorov-Arnold Networks*, `arXiv:2612.08695` (`Machine Learning (cs.LG)`)
- **Contribution:** [#25490 — `contributions/2026-12-10_kan_simulatability_ki2/NOTE.md`](../contributions/2026-12-10_kan_simulatability_ki2/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28266` | **Verifier SHA-256:** `ac99b3d9aec28680bb6e013c1af3c2725bf6c15c72d5fc5b1365c329c25d0953`
- **Verification:** **CLEAN PASS** — `python -W error verify_kan_simulatability_ki2.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true KanSimulatabilityKi2.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q KAN interpretability suites confirming KI_n/KI_e monotonicity, sparsity penalty S=4/5, and exact layerwise error bound e^L = 9/40
- Formalized 20 Init-only Lean 4.36.0 theorems including ki_n_le_ki_e, ki_n_size_factor_bound, and comparison_cross_multiply (ALL_ZERO_BAD)
