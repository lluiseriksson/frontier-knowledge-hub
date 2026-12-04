# CoPlan: Interactive Floorplan Co-Design with Structured Spatial Reasoning and Adaptive Memory: Constructive Lean 4 Universal Floorplan Area Conservation proving disjoint living `aLiv`, bedroom `aBed`, bath `aBath`, and corridor `aCirc` zones tiling total footprint `aTot` satisfy `aLiv + aBed + aBath <= aTot ∧ aTot - (aLiv + aBed + aBath) = aCirc`

- **Original Paper:** Mingchen Gao, Tianyou Bai, Zixiang Zhang, Cheng-Lin Liu, Yan-Ming Zhang, [arXiv:2612.05197](https://arxiv.org/abs/2612.05197)
- **Date (UTC):** 2026-12-04T19:00:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f99d26586167c336`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_coplan_floor_des.py`](src/verify_coplan_floor_des.py), [`lean/CoplanFloorDes.lean`](lean/CoplanFloorDes.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mingchen Gao, Tianyou Bai, Zixiang Zhang, Cheng-Lin Liu, Yan-Ming Zhang ([arXiv:2612.05197](https://arxiv.org/abs/2612.05197), *CoPlan: Interactive Floorplan Co-Design with Structured Spatial Reasoning and Adaptive Memory*) study CoPlan: Interactive Floorplan Co-Design with Structured Spatial Reasoning and Adaptive Memory.

## Our Verified Contribution

1. **Universal Floorplan Area Conservation proving disjoint living `aLiv`, bedroom `aBed`, bath `aBath`, and corridor `aCirc` zones tiling total footprint `aTot` satisfy `aLiv + aBed + aBath <= aTot ∧ aTot - (aLiv + aBed + aBath) = aCirc` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CoPlan Interactive Floorplan Co-Design Disjoint Room-Area Conservation) (Python `0/0/0`, `f99d26586167c336`):** exact-Q/integer verification.
