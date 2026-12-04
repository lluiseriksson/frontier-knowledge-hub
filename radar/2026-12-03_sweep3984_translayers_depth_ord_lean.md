# Sweep #3984 — TransLayers: Video Layered Depth Recovery in Transparent Scenes: Constructive Lean 4 Universal layered-depth ordering proving strict front-to-back transparency separation (`zFront < zMid` and `zMid < zBack`) guarantees positive total depth span `zFront + 2 <= zBack` (`zFront < zBack` and `(zBack - zFront) = (zBack - zMid) + (zMid - zFront)`) (`arXiv:2612.01792`)

- **Date (UTC):** 2026-12-04T09:44:49Z
- **Original author(s):** Jiyuan Hu, Mingwei Li, Zongxin Yang, Yi Yang ([arXiv:2612.01792](https://arxiv.org/abs/2612.01792))
- **Contribution:** `contributions/2026-12-04_translayers-depth-ord-lean` (#3884)
- **Verification:** Python `0/0/0` (`7132e38167c9f2b8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal layered-depth ordering proving strict front-to-back transparency separation (`zFront < zMid` and `zMid < zBack`) guarantees positive total depth span `zFront + 2 <= zBack` (`zFront < zBack` and `(zBack - zFront) = (zBack - zMid) + (zMid - zFront)`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (TransLayers Transparent-Scene Layered-Depth Transitivity) (`0/0/0`):** exact arithmetic audit (`7132e38167c9f2b8`).
