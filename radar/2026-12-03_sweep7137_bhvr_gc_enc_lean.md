# Sweep #7137 — Investigating encounters between black holes in gravitational NBODY simulations of globular clusters using BH-VR: Constructive Lean 4 Universal N-Body BH-Encounter Partition proving partitioning `tot` close black-hole encounters into unbound hyperbolic flybys `fly` and bound binary/GW captures `1 <= cap` (`fly + cap = tot`) yields `fly < tot` and `tot - fly = cap`. (`arXiv:2611.37586`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Gaku Kawashima, Lucy O. McNeill, Shiu-Hang Lee ([arXiv:2611.37586](https://arxiv.org/abs/2611.37586))
- **Contribution:** `contributions/2026-12-04_bhvr-gc-enc-lean` (#6875)
- **Verification:** Python `0/0/0` (`aaaf4ee1ad9e6d24`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal N-Body BH-Encounter Partition proving partitioning `tot` close black-hole encounters into unbound hyperbolic flybys `fly` and bound binary/GW captures `1 <= cap` (`fly + cap = tot`) yields `fly < tot` and `tot - fly = cap`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (BH-VR Globular-Cluster Black-Hole Encounter Flyby-vs-Capture Conservation) (`0/0/0`):** exact arithmetic audit (`aaaf4ee1ad9e6d24`).
