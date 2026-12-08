# Sweep #18698 — QWC Conflict-Graph Coloring & Telescoping Cost-Aware HQNN Readout Search (`arXiv:2612.09774`, Cycle #1581)

- **Date:** 2026-12-08
- **Paper:** *Learning What to Measure: Cost-Aware RL-Guided Readout Selection for Hybrid Quantum Neural Networks*, `arXiv:2612.09774` (`Quantum Machine Learning & Measurement Co-Design (quant-ph, cs.LG)`)
- **Contribution:** [#17431 — `contributions/2026-12-08_hqnn_qwc_readout_selection/NOTE.md`](../contributions/2026-12-08_hqnn_qwc_readout_selection/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18728` | **Lemma ID:** `LEM-2026-12-08-333316940`
- **Verification:** **CLEAN PASS** — python -W error verify_hqnn_qwc_readout_selection.py -> CHECKS=140/140, OVERALL: ALL PASS; lean -DwarningAsError=true HqnnQwcReadoutSelection.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `9a5c2104645ff7ba47f52238e1ae8d9343dd9a0d81d94f4feaf2422b20dddef9`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact QWC conflict-graph DSATUR coloring proof establishing chi_QWC(U_n) = 3 for all ring-neighbor Pauli universes D_n = 6*n (n >= 3) vs G = 1 for Z + ZZ
Exact valid-action masking invariant across |A| = 12*n + 1 actions ensuring nonempty admissible steps (97 actions at n = 8, D_8 = 48)
Exact Q telescoping MDP reward verification for gamma = 1 confirming cumulative return equals J(M_L;S) - J(M_0;S) - L*eta
