# Sweep #5287 — Graph2Road: Remote Sensing Image Generation in Overpass Scenes Guided by Road Graphs: Constructive Lean 4 Universal Overpass Road-Graph Conservation proving ground-level road segments `eGrd` plus elevated overpass segments `eElev >= 1` (`eGrd + eElev = eTot`) enforce `eGrd < eTot ∧ eTot - eGrd = eElev` (`arXiv:2612.05330`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Pan Yin, Haotong Cai, Shuai Yang, Datao Tang, Yuntao Shou, Hao Wang, Kaiyu Li, Cong Zhao, Xiangyong Cao ([arXiv:2612.05330](https://arxiv.org/abs/2612.05330))
- **Contribution:** `contributions/2026-12-04_graph2road-gen-lean` (#5123)
- **Verification:** Python `0/0/0` (`b042eed79fa16626`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Overpass Road-Graph Conservation proving ground-level road segments `eGrd` plus elevated overpass segments `eElev >= 1` (`eGrd + eElev = eTot`) enforce `eGrd < eTot ∧ eTot - eGrd = eElev` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Graph2Road Multi-Level Overpass Road-Graph Edge Conservation) (`0/0/0`):** exact arithmetic audit (`b042eed79fa16626`).
