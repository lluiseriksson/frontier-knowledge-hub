# Sweep #29845 — Parameterized Complexity of Cutwidth and Imbalance (`arXiv:2612.15461`, Cycle #3384)

- **Date:** 2026-12-10
- **Paper:** *Parameterized Complexity of Cutwidth and Imbalance*, `arXiv:2612.15461` (`Computational Complexity (cs.CC)`)
- **Contribution:** [#26754 — `contributions/2026-12-10_cutwidth_imbalance_param/NOTE.md`](../contributions/2026-12-10_cutwidth_imbalance_param/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29750` | **Verifier SHA-256:** `c2f8b01d80c6ac138bb2c86e5cf5ff309faa26af347b8144df0ded3bec0453b4`
- **Verification:** **CLEAN PASS** — `python -W error verify_cutwidth_imbalance_param.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CutwidthImbalanceParam.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact graph-layout suites confirming cutwidth/imbalance enumerations on K_4, P_4, and K_{2,3} structural parameter inequalities
- Formalized 20 Init-only Lean 4.36.0 theorems including vertex_integrity_split_bound, twin_cover_le_vertex_integrity, and layout_cut_edge_conservation (ALL_ZERO_BAD)
