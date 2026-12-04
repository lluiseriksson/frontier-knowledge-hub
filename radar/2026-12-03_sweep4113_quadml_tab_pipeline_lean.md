# Sweep #4113 — QuadML: A General-Purpose, Open-Source Executable Machine Learning Framework for Tabular Data: Constructive Lean 4 Universal K-fold split conservation proving for `1 <= K` folds of size `M`, training folds `(K - 1) * M` plus one held-out validation fold `M` conserve exact dataset cardinality `(K - 1) * M + M = K * M` (`arXiv:2612.01423`)

- **Date (UTC):** 2026-12-04T09:45:17Z
- **Original author(s):** Hamed Mirzakhani, Giovanni Baj, Pooya Mohammadi Kazaj, Chaimae Bahou, Ali Hashemi Gheinani, Christoph Graeni ([arXiv:2612.01423](https://arxiv.org/abs/2612.01423))
- **Contribution:** `contributions/2026-12-04_quadml-tab-pipeline-lean` (#4013)
- **Verification:** Python `0/0/0` (`2955a45f3bb1d89f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal K-fold split conservation proving for `1 <= K` folds of size `M`, training folds `(K - 1) * M` plus one held-out validation fold `M` conserve exact dataset cardinality `(K - 1) * M + M = K * M` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (QuadML K-Fold Tabular Cross-Validation Split Conservation) (`0/0/0`):** exact arithmetic audit (`2955a45f3bb1d89f`).
