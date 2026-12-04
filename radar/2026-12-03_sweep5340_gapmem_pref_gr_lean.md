# Sweep #5340 — GAPMem: Boundary-First Graph-Constrained Preference Memory Formation for Personalized LLM Agents: Constructive Lean 4 Universal Preference-Graph Pruning Conservation proving boundary-consistent preference edges `eKeep` plus conflicting pruned edges `ePrune` (`eKeep + ePrune = eRaw`) enforce `eKeep <= eRaw ∧ eRaw - eKeep = ePrune` (`arXiv:2612.05422`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Tao Yu, Deliang Wen, Ke Sun, Yu Wang ([arXiv:2612.05422](https://arxiv.org/abs/2612.05422))
- **Contribution:** `contributions/2026-12-04_gapmem-pref-gr-lean` (#5176)
- **Verification:** Python `0/0/0` (`d1c120a930f8a900`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Preference-Graph Pruning Conservation proving boundary-consistent preference edges `eKeep` plus conflicting pruned edges `ePrune` (`eKeep + ePrune = eRaw`) enforce `eKeep <= eRaw ∧ eRaw - eKeep = ePrune` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (GAPMem Boundary-First Preference-Memory Graph Edge Conservation) (`0/0/0`):** exact arithmetic audit (`d1c120a930f8a900`).
