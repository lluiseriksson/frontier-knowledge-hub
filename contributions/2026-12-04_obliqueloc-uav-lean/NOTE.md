# ObliqueLoc: Continuous Oblique-View UAV Geo-Localization Using a Georeferenced 2D Map: Constructive Lean 4 Universal Map-Anchor Drift Bound proving that if map-match residual `eMap` plus short-window odometry drift `eOdom` stay below mission tolerance `eTol` (`eMap + eOdom <= eTol`), tightening oblique-map alignment `eMap' <= eMap` preserves `eMap' + eOdom <= eTol`

- **Original Paper:** Yu Liu, Xiaoran Zhang, Kejie Li, Huaxin Xiao, [arXiv:2612.04930](https://arxiv.org/abs/2612.04930)
- **Date (UTC):** 2026-12-04T18:59:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`203d488f400be780`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_obliqueloc_uav.py`](src/verify_obliqueloc_uav.py), [`lean/ObliquelocUav.lean`](lean/ObliquelocUav.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yu Liu, Xiaoran Zhang, Kejie Li, Huaxin Xiao ([arXiv:2612.04930](https://arxiv.org/abs/2612.04930), *ObliqueLoc: Continuous Oblique-View UAV Geo-Localization Using a Georeferenced 2D Map*) study ObliqueLoc: Continuous Oblique-View UAV Geo-Localization Using a Georeferenced 2D Map.

## Our Verified Contribution

1. **Universal Map-Anchor Drift Bound proving that if map-match residual `eMap` plus short-window odometry drift `eOdom` stay below mission tolerance `eTol` (`eMap + eOdom <= eTol`), tightening oblique-map alignment `eMap' <= eMap` preserves `eMap' + eOdom <= eTol` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ObliqueLoc Continuous UAV Map-Anchor Localization Error Bound) (Python `0/0/0`, `203d488f400be780`):** exact-Q/integer verification.
