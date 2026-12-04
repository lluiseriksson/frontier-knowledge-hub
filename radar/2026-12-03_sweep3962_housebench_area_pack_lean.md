# Sweep #3962 — HouseBench: Would You Live in a Generated Floor Plan?: Constructive Lean 4 Universal floor-plan packing conservation proving any valid generated layout whose room area `aRoom` fits inside building envelope `aEnv` (`aRoom <= aEnv`) decomposes `aEnv` into exact room area plus residual circulation area (`aRoom + (aEnv - aRoom) = aEnv`) (`arXiv:2612.01873`)

- **Date (UTC):** 2026-12-04T09:44:43Z
- **Original author(s):** Yuxin Yang, Sizhong Qin, Wenjun Zhuang, Qing Cai, Wenjie Liao, Xinzheng Lu ([arXiv:2612.01873](https://arxiv.org/abs/2612.01873))
- **Contribution:** `contributions/2026-12-04_housebench-area-pack-lean` (#3862)
- **Verification:** Python `0/0/0` (`4df4deb0359a1028`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal floor-plan packing conservation proving any valid generated layout whose room area `aRoom` fits inside building envelope `aEnv` (`aRoom <= aEnv`) decomposes `aEnv` into exact room area plus residual circulation area (`aRoom + (aEnv - aRoom) = aEnv`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (HouseBench Generated Floor-Plan Area-Envelope Conservation) (`0/0/0`):** exact arithmetic audit (`4df4deb0359a1028`).
