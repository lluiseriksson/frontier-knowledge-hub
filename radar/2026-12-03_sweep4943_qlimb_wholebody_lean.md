# Sweep #4943 — QLIMB: End-to-End Whole-Body Control for Quadruped Loco-Manipulation and Balance on Complex Terrains: Constructive Lean 4 Universal Four-Limb Torque-Budget Bound proving that when locomotion limbs `t1 + t2 + t3` plus manipulation limb `t4` stay within whole-body power cap `tCap`, increasing arm effort `t4` reduces available stance headroom `tCap - t4` while preserving `t1 + t2 + t3 <= tCap - t4` (`arXiv:2612.04860`)

- **Date (UTC):** 2026-12-04T18:59:26Z
- **Original author(s):** Quancheng Qian, Peng Zhai, Zonghao Zhang, Long Yang, Yujie Xiong, Yuqi Li, Yueqi Zhang, Kangmai Hu, Mingyu Liu, Lihua Zhang ([arXiv:2612.04860](https://arxiv.org/abs/2612.04860))
- **Contribution:** `contributions/2026-12-04_qlimb-wholebody-lean` (#4797)
- **Verification:** Python `0/0/0` (`4e44c9f6f16d9461`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Four-Limb Torque-Budget Bound proving that when locomotion limbs `t1 + t2 + t3` plus manipulation limb `t4` stay within whole-body power cap `tCap`, increasing arm effort `t4` reduces available stance headroom `tCap - t4` while preserving `t1 + t2 + t3 <= tCap - t4` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (QLIMB Quadruped Whole-Body Four-Limb Actuation Capacity Bound) (`0/0/0`):** exact arithmetic audit (`4e44c9f6f16d9461`).
