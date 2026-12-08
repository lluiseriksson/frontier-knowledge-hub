# Sweep #20648 — Silent Unpairing: How Mid-Training Probes Break Same-Seed Comparisons and Can Enable Selection Bias (`arXiv:2612.11286`, Cycle #2196)

- **Date:** 2026-12-08
- **Paper:** *Silent Unpairing: How Mid-Training Probes Break Same-Seed Comparisons and Can Enable Selection Bias*, `arXiv:2612.11286` (`Same-Seed Evaluation & Selection Bias (cs.LG, cs.AI)`)
- **Contribution:** [#18862 — `contributions/2026-12-08_silent_unpairing_selection_optimism/NOTE.md`](../contributions/2026-12-08_silent_unpairing_selection_optimism/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20678` | **Verifier SHA-256:** `05705f51ac6d3ae3d83d7494148bea8760864c47832ea873b81f3a52c8968492`
- **Verification:** **CLEAN PASS** — `python -W error verify_silent_unpairing_selection_optimism.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SilentUnpairingSelectionOptimism.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q finite-probe candidate distributions confirming paired optimism Decomposition O >= max_j mu_j - E[mu_J] >= 0
- Formalized 20 Init-only Lean 4.36.0 theorems including max2_pointwise_dom, max2_avg_dominates, and max2_comm (ALL_ZERO_BAD)
