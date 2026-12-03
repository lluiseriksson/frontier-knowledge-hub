# Sweep #636 — Successive Removal of Soltes Vertices: Constructive Lean 4 Complete All-n Classification of Soltes Cycles (C_n iff n = 11) & K_n / Star Obstructions (`arXiv:2612.02655`)

- **Date (UTC):** 2026-12-03T04:38:56Z
- **Original author(s):** Andrey A. Dobrynin ([arXiv:2612.02655](https://arxiv.org/abs/2612.02655))
- **Contribution:** `contributions/2026-12-03_soltes-vertices-wiener-complete-cycle-iff-11-classification-lean` (#620)
- **Verification:** Python `0/0/0` (`e5313da41830b828`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Complete All-`n` Classification of Soltes Cycles (`C_n` iff `n = 11`) (Lean 4 `3/3`, `0 Classical.choice`):** proves no even cycle is Soltes (`(k - 3)^2 != 7`) and `W(C_{2k+1}) = W(P_{2k}) <-> k = 5` (`W(C_{11}) = 165`), plus `K_n` and star obstructions.
  - **Exact BFS Wiener Index Audit (`0/0/0`):** checks `P_n, K_n, C_n` (`n = 3..25`) and stars (`m = 2..15`), confirming `C_{11}` uniqueness (`11/11` Soltes vertices).
