# Sweep #389 — Near-Optimal Almost-Ramsey Spanning Tree Covers via Layered Clusterings: Constructive Lean 4 Bidirectional Shifted-Cut Reduction & Concrete Graph Audits (`arXiv:2612.01837`)

- **Date (UTC):** 2026-12-02T18:38:19Z
- **Original author(s):** Michael Elkin & Idan Shabat ([arXiv:2612.01837](https://arxiv.org/abs/2612.01837))
- **Contribution:** `contributions/2026-12-02_almost-ramsey-spanning-tree-covers-layered-clusterings-lean` (#371)
- **Verification:** Python `0/0/0` (`165a58165b82d7b9`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Exact Exhaustive & Concrete-Graph Combinatorial Verification:** audits shifted-cut backward-reduction pigeonhole containment across `264` parameter configurations and verifies bidirectional realizations on `C_12 (s=3, alpha=1)`, `Q_3 (s=2, alpha=3)`, and Petersen `(s=5, alpha=1)`.
  - **Constructive Lean 4 Formalization (`4/4` theorems, `0 Classical.choice`, `1` axiom-free):** proves backward shifted-cut cluster containment, forward bounded-diameter stretch bound, stretch comparison vs girth lower bound & Gupta's bound, and zero-axiom `k = 2` benchmarks.
