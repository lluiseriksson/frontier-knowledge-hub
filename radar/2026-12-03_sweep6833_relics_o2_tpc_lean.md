# Sweep #6833 — Oxygen Outgassing Measurements and Mitigation for the RELICS Liquid Xenon Time Projection Chamber: Constructive Lean 4 Universal Outgassing Mitigation Drop proving baking PTFE/vessel components reduces O2 outgassing rate from `rRaw` to `1 <= rBake` (`rBake < rRaw`), removing `rRaw - rBake` with `1 ≤ rRaw - rBake`, `rRaw - rBake < rRaw`, and `(rRaw - rBake) + rBake = rRaw`. (`arXiv:2611.37424`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Jingfan Gu, Jiachen Yu, Chang Cai et al. ([arXiv:2611.37424](https://arxiv.org/abs/2611.37424))
- **Contribution:** `contributions/2026-12-04_relics-o2-tpc-lean` (#6572)
- **Verification:** Python `0/0/0` (`a5b60ef6c673c691`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Outgassing Mitigation Drop proving baking PTFE/vessel components reduces O2 outgassing rate from `rRaw` to `1 <= rBake` (`rBake < rRaw`), removing `rRaw - rBake` with `1 ≤ rRaw - rBake`, `rRaw - rBake < rRaw`, and `(rRaw - rBake) + rBake = rRaw`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (RELICS Liquid-Xenon TPC Oxygen-Outgassing Bakeout-Mitigation Bound) (`0/0/0`):** exact arithmetic audit (`a5b60ef6c673c691`).
