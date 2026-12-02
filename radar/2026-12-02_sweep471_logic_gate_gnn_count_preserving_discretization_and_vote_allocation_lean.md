# Sweep #471 — Logic Gate GNNs with Exact Count-Preserving Rules: Constructive Lean 4 Discretization (eq:count), Greedy Vote-Allocation Completeness & End-to-End Audit (`arXiv:2612.02147`)

- **Date (UTC):** 2026-12-02T22:32:01Z
- **Original author(s):** Dehn Xu, Tim Katzke & Emmanuel Müller ([arXiv:2612.02147](https://arxiv.org/abs/2612.02147))
- **Contribution:** `contributions/2026-12-02_logic-gate-gnn-count-preserving-discretization-and-vote-allocation-lean` (#454)
- **Verification:** Python `0/0/0` (`8c51766fcd5e749d`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Exact Discretization (`eq:count`) & Constructive Greedy Vote-Allocation Completeness (Lean 4 `5/5`, `0 Classical.choice`, `1` axiom-free):** proves rational-to-floor-integer equivalence over `Int`, soundness & constructive completeness via `greedyAlloc`, complement-vote duality, and a zero-axiom Figure 1 quarter-grid & `2^{2^D}` cert.
  - **1,620-Triple Discretization & End-to-End Logic-GNN Audit (`0/0/0`):** verifies `1,620` `(k, p/q, V)` threshold discretizations, 100% exact GNN-vs-rule prediction equivalence on a 6-node 4-gate graph (`24` positive+complement checks), and `64/64` Boolean duality checks.
