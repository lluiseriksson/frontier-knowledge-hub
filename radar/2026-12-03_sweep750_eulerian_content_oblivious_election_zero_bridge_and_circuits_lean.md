# Sweep #750 — Composable Content-Oblivious Leader Election on Eulerian Graphs: Constructive Lean 4 Universal Zero-Bridge Cut-Parity Theorem, Pulse Conservation & Zero-Axiom [] K_5/Octahedron Circuits (`arXiv:2612.04090`)

- **Date (UTC):** 2026-12-03T07:03:07Z
- **Original author(s):** Fabian Frei, Ran Gelles, Ahmed Ghazy & Alexandre Nolin ([arXiv:2612.04090](https://arxiv.org/abs/2612.04090))
- **Contribution:** `contributions/2026-12-03_eulerian-content-oblivious-election-zero-bridge-and-circuits-lean` (#725)
- **Verification:** Python `0/0/0` (`38e1cdaec390ac39`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal Eulerian Zero-Bridge Cut-Parity Theorem & `2` Zero-Axiom `[]` Pulse/Circuit Kernels (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** certifies every connected Eulerian graph has `mincut >= 2` and explicit `K_5`/octahedron tours.
  - **7-Graph Exhaustive Cut-Parity & Hierholzer Circuit Audit (`0/0/0`):** checks every cut across `C_5..K_7` and exact vertex pulse balance `#in == #out == deg/2`.
