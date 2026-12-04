# Sweep #3891 — UnloadBench: A Closed-Loop, Ground-Truth-Free Benchmark for Robotic Truck Unloading and Depalletizing: Constructive Lean 4 Universal closed-loop inventory conservation proving unloaded plus remaining palletized boxes (`nUnl + nRem = nPal`) bounds completed picks (`nUnl <= nPal`) and uniquely fixes remaining cargo (`nRem = nPal - nUnl`) (`arXiv:2612.02100`)

- **Date (UTC):** 2026-12-04T09:44:27Z
- **Original author(s):** Haohua Que, Yishan Wang, Haojia Gao, Mingkai Liu, Qian Zhang, Aolin You ([arXiv:2612.02100](https://arxiv.org/abs/2612.02100))
- **Contribution:** `contributions/2026-12-04_unloadbench-depal-lean` (#3791)
- **Verification:** Python `0/0/0` (`65a072c4a2051b45`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal closed-loop inventory conservation proving unloaded plus remaining palletized boxes (`nUnl + nRem = nPal`) bounds completed picks (`nUnl <= nPal`) and uniquely fixes remaining cargo (`nRem = nPal - nUnl`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (UnloadBench Robotic Depalletizing Box-Inventory Conservation Law) (`0/0/0`):** exact arithmetic audit (`65a072c4a2051b45`).
