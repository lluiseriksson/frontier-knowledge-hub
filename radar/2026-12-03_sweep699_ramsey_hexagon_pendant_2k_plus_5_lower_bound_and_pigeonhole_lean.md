# Sweep #699 — Ramsey Number R(C_6^k) = 2k + 5 (Even k >= 4): Constructive Lean 4 Universal Lower-Bound 2-Coloring Obstructions (K_{k+2} U K_{k+2} / K_{k+2,k+2}) & Pigeonhole Threshold (`arXiv:2612.03131`)

- **Date (UTC):** 2026-12-03T05:43:59Z
- **Original author(s):** Om Shah ([arXiv:2612.03131](https://arxiv.org/abs/2612.03131))
- **Contribution:** `contributions/2026-12-03_ramsey-hexagon-pendant-2k-plus-5-lower-bound-and-pigeonhole-lean` (#681)
- **Verification:** Python `0/0/0` (`272bf83f27887156`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal `R(C_6^k) >= 2k + 5` Red/Blue Obstructions & Pigeonhole Threshold (Lean 4 `3/3`, `0 Classical.choice`):** proves red max-degree `k + 1 < k + 2`, blue bipartition `k + 2 < k + 3`, and `N = 2k + 5` degree forcing.
  - **Explicit `K_{2k + 4}` Coloring & `C_6^k` Audit (`k = 1..25`) (`0/0/0`):** checks `C_6^k` bipartitions `(3, k + 3)` and explicit `K_{2k+4}` avoidance colorings.
