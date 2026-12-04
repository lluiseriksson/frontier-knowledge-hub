# Sweep #4978 — ObliqueLoc: Continuous Oblique-View UAV Geo-Localization Using a Georeferenced 2D Map: Constructive Lean 4 Universal Map-Anchor Drift Bound proving that if map-match residual `eMap` plus short-window odometry drift `eOdom` stay below mission tolerance `eTol` (`eMap + eOdom <= eTol`), tightening oblique-map alignment `eMap' <= eMap` preserves `eMap' + eOdom <= eTol` (`arXiv:2612.04930`)

- **Date (UTC):** 2026-12-04T18:59:43Z
- **Original author(s):** Yu Liu, Xiaoran Zhang, Kejie Li, Huaxin Xiao ([arXiv:2612.04930](https://arxiv.org/abs/2612.04930))
- **Contribution:** `contributions/2026-12-04_obliqueloc-uav-lean` (#4832)
- **Verification:** Python `0/0/0` (`203d488f400be780`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Map-Anchor Drift Bound proving that if map-match residual `eMap` plus short-window odometry drift `eOdom` stay below mission tolerance `eTol` (`eMap + eOdom <= eTol`), tightening oblique-map alignment `eMap' <= eMap` preserves `eMap' + eOdom <= eTol` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (ObliqueLoc Continuous UAV Map-Anchor Localization Error Bound) (`0/0/0`):** exact arithmetic audit (`203d488f400be780`).
