# Silent Unpairing: How Mid-Training Probes Break Same-Seed Comparisons and Can Enable Selection Bias (`arXiv:2612.11286`)

- **Cycle:** `#2196` | **Contrib:** `#18862` | **Sweep:** `#20648`
- **Opportunity ID:** `OPP-2026-12-08-20678`
- **Domain:** `Same-Seed Evaluation & Selection Bias (cs.LG, cs.AI)`
- **Python Verifier (`-W error`):** [`verify_silent_unpairing_selection_optimism.py`](./verify_silent_unpairing_selection_optimism.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=05705f51ac6d3ae3d83d7494148bea8760864c47832ea873b81f3a52c8968492`
- **Lean 4.36.0 Module:** [`lean/SilentUnpairingSelectionOptimism.lean`](./lean/SilentUnpairingSelectionOptimism.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies selected-placement optimism O = E[D_J - mu_J] >= max_j mu_j - E[mu_J] >= 0 and max2 convexity.

- Verified 3 exact-Q finite-probe candidate distributions confirming paired optimism Decomposition O >= max_j mu_j - E[mu_J] >= 0
- Formalized 20 Init-only Lean 4.36.0 theorems including max2_pointwise_dom, max2_avg_dominates, and max2_comm (ALL_ZERO_BAD)
