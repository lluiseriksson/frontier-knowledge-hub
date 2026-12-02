# Sweep #415 — Optimal Edge-Fault-Tolerant Unpaired Disjoint Path Covers of Star Graphs: Lean 4 Sharpness Obstruction, Bipartite Balance & S_4 Constructive Audit (`arXiv:2612.01311`)

- **Date (UTC):** 2026-12-02T19:50:52Z
- **Original author(s):** Meiqin Wang, Min Xu & Ning Zhang ([arXiv:2612.01311](https://arxiv.org/abs/2612.01311))
- **Contribution:** `contributions/2026-12-02_star-graph-edge-fault-tolerant-unpaired-dpc-sharpness-and-s4-lean` (#398)
- **Verification:** Python `0/0/0` (`340ccda074afc5a9`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Constructive Lean 4 Formalization (`4/4`, `0 Classical.choice`, `1` axiom-free):** proves the exact `|F| + k <= n - 2` degree-`1` sharpness obstruction for `(n-1)`-regular star graphs `S_n`, spanning `k`-DPC edge/degree identity, bipartite endpoint parity balance, and a zero-axiom certificate for `S_4, S_5, S_6` invariants.
  - **First-Principles `S_4` Combinatorial Audit:** constructs `S_4` (`24` vertices, `36` edges, `3`-regular, bipartite `12+12`), verifies explicit Hamiltonian paths under `4` single-edge faults (`k=1, |F|=1`) and explicit spanning unpaired `2`-DPCs (`k=2, |F|=0`).
