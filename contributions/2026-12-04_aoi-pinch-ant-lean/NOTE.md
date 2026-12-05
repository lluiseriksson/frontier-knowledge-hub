# AoI-Aware Joint Scheduling and Reconfiguration in Pinching-Antenna Uplinks via Hybrid-Action DRL: Constructive Lean 4 Universal AoI-Headroom Conservation proving incurring `1 <= dRec` reconfiguration slots while keeping `aCur + dRec <= aLim` strictly respects deadline `aCur < aLim` and shrinks residual AoI margin `aLim - (aCur + dRec) < aLim - aCur`

- **Original Paper:** Muhammad Abu Baker, Boqun Zhao, Weibin Hou, Xinyue Zhang, Xingqi Zhang, [arXiv:2612.06136](https://arxiv.org/abs/2612.06136)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`061a1cc8545e58fe`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_aoi_pinch_ant.py`](src/verify_aoi_pinch_ant.py), [`lean/AoiPinchAnt.lean`](lean/AoiPinchAnt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Muhammad Abu Baker, Boqun Zhao, Weibin Hou, Xinyue Zhang, Xingqi Zhang ([arXiv:2612.06136](https://arxiv.org/abs/2612.06136), *AoI-Aware Joint Scheduling and Reconfiguration in Pinching-Antenna Uplinks via Hybrid-Action DRL*) study AoI-Aware Joint Scheduling and Reconfiguration in Pinching-Antenna Uplinks via Hybrid-Action DRL.

## Our Verified Contribution

1. **Universal AoI-Headroom Conservation proving incurring `1 <= dRec` reconfiguration slots while keeping `aCur + dRec <= aLim` strictly respects deadline `aCur < aLim` and shrinks residual AoI margin `aLim - (aCur + dRec) < aLim - aCur` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Pinching-Antenna Uplink AoI-Reconfiguration Budget Law) (Python `0/0/0`, `061a1cc8545e58fe`):** exact-Q/integer verification.
