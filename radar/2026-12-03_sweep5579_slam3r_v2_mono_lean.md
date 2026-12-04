# Sweep #5579 — SLAM3R-V2: Globally Consistent Dense SLAM from Monocular RGB Videos: Constructive Lean 4 Universal Loop-Closure Zero-Drift Characterization proving three sequential camera displacements `d1, d2, d3 : Int` form a globally consistent closed loop (`d1 + d2 + d3 = 0`) if and only if the closing edge satisfies `d3 = -(d1 + d2)` (`arXiv:2612.05911`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Yuzheng Liu, Siyan Dong, Jincheng Han, Yi Ma, Yanchao Yang, Baoquan Chen ([arXiv:2612.05911](https://arxiv.org/abs/2612.05911))
- **Contribution:** `contributions/2026-12-04_slam3r-v2-mono-lean` (#5415)
- **Verification:** Python `0/0/0` (`fb87f390ab30236a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Loop-Closure Zero-Drift Characterization proving three sequential camera displacements `d1, d2, d3 : Int` form a globally consistent closed loop (`d1 + d2 + d3 = 0`) if and only if the closing edge satisfies `d3 = -(d1 + d2)` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (SLAM3R-V2 Monocular Global Loop-Closure Displacement Conservation) (`0/0/0`):** exact arithmetic audit (`fb87f390ab30236a`).
