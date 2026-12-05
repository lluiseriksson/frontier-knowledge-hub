# Sweep #5810 — AoI-Aware Joint Scheduling and Reconfiguration in Pinching-Antenna Uplinks via Hybrid-Action DRL: Constructive Lean 4 Universal AoI-Headroom Conservation proving incurring `1 <= dRec` reconfiguration slots while keeping `aCur + dRec <= aLim` strictly respects deadline `aCur < aLim` and shrinks residual AoI margin `aLim - (aCur + dRec) < aLim - aCur` (`arXiv:2612.06136`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Muhammad Abu Baker, Boqun Zhao, Weibin Hou, Xinyue Zhang, Xingqi Zhang ([arXiv:2612.06136](https://arxiv.org/abs/2612.06136))
- **Contribution:** `contributions/2026-12-04_aoi-pinch-ant-lean` (#5634)
- **Verification:** Python `0/0/0` (`061a1cc8545e58fe`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal AoI-Headroom Conservation proving incurring `1 <= dRec` reconfiguration slots while keeping `aCur + dRec <= aLim` strictly respects deadline `aCur < aLim` and shrinks residual AoI margin `aLim - (aCur + dRec) < aLim - aCur` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Pinching-Antenna Uplink AoI-Reconfiguration Budget Law) (`0/0/0`):** exact arithmetic audit (`061a1cc8545e58fe`).
