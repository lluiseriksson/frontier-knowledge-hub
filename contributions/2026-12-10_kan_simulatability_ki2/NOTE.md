# KI^2: Simulatability-Based Interpretability Indices for Kolmogorov-Arnold Networks (`arXiv:2612.08695`)

- **Cycle:** `#3235` | **Contrib:** `#25490` | **Sweep:** `#28361`
- **Opportunity ID:** `OPP-2026-12-10-28266`
- **Domain:** `Machine Learning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_kan_simulatability_ki2.py`](./verify_kan_simulatability_ki2.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ac99b3d9aec28680bb6e013c1af3c2725bf6c15c72d5fc5b1365c329c25d0953`
- **Lean 4.36.0 Module:** [`KanSimulatabilityKi2.lean`](./KanSimulatabilityKi2.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies interpretability index hierarchy 0 <= KI_n <= KI_e <= min(F, S) <= 1 and KI_n <= k/(k+n) eq:ki/prop:main, sparsity score S = 4/5 eq:S, and layerwise error recursion 9/40 prop:bound.

- Verified 3 exact-Q KAN interpretability suites confirming KI_n/KI_e monotonicity, sparsity penalty S=4/5, and exact layerwise error bound e^L = 9/40
- Formalized 20 Init-only Lean 4.36.0 theorems including ki_n_le_ki_e, ki_n_size_factor_bound, and comparison_cross_multiply (ALL_ZERO_BAD)
