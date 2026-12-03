# Sweep #552 — Modal Logic & Graph Neural Networks: Constructive Lean 4 Arbitrary-Depth GNN & Graded Modal Logic Counting-Bisimulation Invariance + Universal C_6 vs 2K_3 Barrier (`arXiv:2612.02011`)

- **Date (UTC):** 2026-12-03T01:47:29Z
- **Original author(s):** Antti Kuusito & Carsten Lutz ([arXiv:2612.02011](https://arxiv.org/abs/2612.02011))
- **Contribution:** `contributions/2026-12-03_gnn-graded-modal-logic-bisimulation-invariance-and-c6-2k3-barrier-lean` (#536)
- **Verification:** Python `0/0/0` (`18de1600252c7b85`), Lean 4.36.0 `3/3` (`[propext]` only, `0 Classical.choice`)
- **Key verified results:**
  - **Arbitrary-Depth GNN & GML Bisimulation Invariance + `C_6` vs `2 K_3` Barrier (Lean 4 `3/3`, `[propext]` only, `0 Classical.choice`):** proves all sum-GNNs at all depths `t` and all GML formulas `φ` are invariant under counting bisimulations and coincide identically on `C_6` and `2 K_3`.
  - **51-Check GNN/GML Expressivity & Marked-Triangle Audit (`0/0/0`):** verifies 27 8-round GNNs, 24 GML formulas, and a marked-node GML triangle separator.
