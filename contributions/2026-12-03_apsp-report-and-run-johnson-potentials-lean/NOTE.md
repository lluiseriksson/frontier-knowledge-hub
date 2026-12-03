# Report-and-Run Optimal APSP in Sparse Graphs: Constructive Lean 4 Universal Johnson Potential Path/Cycle Invariance, Negative-Cycle Obstruction & Zero-Axiom [] 5-Vertex Certificate

- **Original Paper:** Ken-ichi Kawarabayashi & Yu Kohara, [arXiv:2612.03886](https://arxiv.org/abs/2612.03886)
- **Date (UTC):** 2026-12-03T09:22:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d45f6cfcbc9fd3da`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_apsp_report_and_run_potentials.py`](src/verify_apsp_report_and_run_potentials.py), [`lean/APSPReportAndRunPotentials.lean`](lean/APSPReportAndRunPotentials.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ken-ichi Kawarabayashi and Yu Kohara ([arXiv:2612.03886](https://arxiv.org/abs/2612.03886), *Report-and-Run: A Simple Optimal Algorithm for All-Pairs Shortest Paths in Sparse Graphs*) present a simple deterministic `O(n^2)` comparison-addition algorithm solving APSP or detecting negative cycles on sparse `n`-vertex, `O(n)`-edge directed graphs.

## Our Verified Contribution

1. **Universal Johnson Potential Path-Telescoping & Cycle-Weight Invariance, Universal Negative-Cycle Obstruction & Zero-Axiom `[]` 5-Vertex Nonnegative-Reweighting Certificate (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively that potential reweighting preserves all cycle weights and shifts every `s->t` path by `h(s) - h(t)`, proves no potential makes a negative cycle nonnegative, and certifies exact 9-edge nonnegative reweighting on a sparse negative-weight graph with zero axioms.
2. **Exact 25-Pair Reweighted-Dijkstra vs Floyd-Warshall APSP & Negative-Cycle Detection Audit (Python `0/0/0`):** certifies `25/25` exact distance agreement and Bellman-Ford negative-cycle detection.
