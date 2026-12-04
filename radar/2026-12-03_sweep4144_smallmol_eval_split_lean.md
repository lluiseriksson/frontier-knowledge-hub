# Sweep #4144 — Reliable evaluation for small molecule machine learning: Constructive Lean 4 Universal scaffold-split conservation proving disjoint molecular train `tr`, validation `va`, and test `te` splits conserve dataset size across any merge grouping (`(tr + va) + te = tr + (va + te)`) (`arXiv:2612.01328`)

- **Date (UTC):** 2026-12-04T09:45:23Z
- **Original author(s):** Leopold Brinkmann, Rayk Kretzschmar, Jonas A. Emmert, Gordan Prastalo, Alberto Dalla Tomba, Fleming Kretschmer ([arXiv:2612.01328](https://arxiv.org/abs/2612.01328))
- **Contribution:** `contributions/2026-12-04_smallmol-eval-split-lean` (#4044)
- **Verification:** Python `0/0/0` (`82920694bf32b4c4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal scaffold-split conservation proving disjoint molecular train `tr`, validation `va`, and test `te` splits conserve dataset size across any merge grouping (`(tr + va) + te = tr + (va + te)`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Small-Molecule ML Disjoint Train-Val-Test Scaffold-Split Conservation) (`0/0/0`):** exact arithmetic audit (`82920694bf32b4c4`).
