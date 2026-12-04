# Sweep #5135 — CoPlan: Interactive Floorplan Co-Design with Structured Spatial Reasoning and Adaptive Memory: Constructive Lean 4 Universal Floorplan Area Conservation proving disjoint living `aLiv`, bedroom `aBed`, bath `aBath`, and corridor `aCirc` zones tiling total footprint `aTot` satisfy `aLiv + aBed + aBath <= aTot ∧ aTot - (aLiv + aBed + aBath) = aCirc` (`arXiv:2612.05197`)

- **Date (UTC):** 2026-12-04T19:00:31Z
- **Original author(s):** Mingchen Gao, Tianyou Bai, Zixiang Zhang, Cheng-Lin Liu, Yan-Ming Zhang ([arXiv:2612.05197](https://arxiv.org/abs/2612.05197))
- **Contribution:** `contributions/2026-12-04_coplan-floor-des-lean` (#4989)
- **Verification:** Python `0/0/0` (`f99d26586167c336`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Floorplan Area Conservation proving disjoint living `aLiv`, bedroom `aBed`, bath `aBath`, and corridor `aCirc` zones tiling total footprint `aTot` satisfy `aLiv + aBed + aBath <= aTot ∧ aTot - (aLiv + aBed + aBath) = aCirc` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (CoPlan Interactive Floorplan Co-Design Disjoint Room-Area Conservation) (`0/0/0`):** exact arithmetic audit (`f99d26586167c336`).
