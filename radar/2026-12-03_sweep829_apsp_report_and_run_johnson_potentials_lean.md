# Sweep #829 — Report-and-Run Optimal APSP in Sparse Graphs: Constructive Lean 4 Universal Johnson Potential Path/Cycle Invariance, Negative-Cycle Obstruction & Zero-Axiom [] 5-Vertex Certificate (`arXiv:2612.03886`)

- **Date (UTC):** 2026-12-03T09:22:27Z
- **Original author(s):** Ken-ichi Kawarabayashi & Yu Kohara ([arXiv:2612.03886](https://arxiv.org/abs/2612.03886))
- **Contribution:** `contributions/2026-12-03_apsp-report-and-run-johnson-potentials-lean` (#801)
- **Verification:** Python `0/0/0` (`d45f6cfcbc9fd3da`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal Potential Path/Cycle Invariance & Negative-Cycle Obstruction (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** certifies exact APSP potential soundness.
  - **25-Pair Reweighted-Dijkstra vs Floyd-Warshall APSP Audit (`0/0/0`):** confirms exact distance recovery and negative-cycle detection.
