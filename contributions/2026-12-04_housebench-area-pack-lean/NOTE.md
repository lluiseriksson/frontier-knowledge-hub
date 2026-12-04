# HouseBench: Would You Live in a Generated Floor Plan?: Constructive Lean 4 Universal floor-plan packing conservation proving any valid generated layout whose room area `aRoom` fits inside building envelope `aEnv` (`aRoom <= aEnv`) decomposes `aEnv` into exact room area plus residual circulation area (`aRoom + (aEnv - aRoom) = aEnv`)

- **Original Paper:** Yuxin Yang, Sizhong Qin, Wenjun Zhuang, Qing Cai, Wenjie Liao, Xinzheng Lu, [arXiv:2612.01873](https://arxiv.org/abs/2612.01873)
- **Date (UTC):** 2026-12-04T09:44:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4df4deb0359a1028`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_housebench_area_pack.py`](src/verify_housebench_area_pack.py), [`lean/HousebenchAreaPack.lean`](lean/HousebenchAreaPack.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuxin Yang, Sizhong Qin, Wenjun Zhuang, Qing Cai, Wenjie Liao, Xinzheng Lu ([arXiv:2612.01873](https://arxiv.org/abs/2612.01873), *HouseBench: Would You Live in a Generated Floor Plan?*) study HouseBench: Would You Live in a Generated Floor Plan?.

## Our Verified Contribution

1. **Universal floor-plan packing conservation proving any valid generated layout whose room area `aRoom` fits inside building envelope `aEnv` (`aRoom <= aEnv`) decomposes `aEnv` into exact room area plus residual circulation area (`aRoom + (aEnv - aRoom) = aEnv`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (HouseBench Generated Floor-Plan Area-Envelope Conservation) (Python `0/0/0`, `4df4deb0359a1028`):** exact-Q/integer verification.
