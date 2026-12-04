# Sweep #4977 — Learning Memory Update Policies for Streaming Video Understanding through Reinforcement Learning: Constructive Lean 4 Universal Memory-Slot Capacity Invariant proving that starting within capacity `m0 <= mCap`, inserting `nIns` new frame tokens while evicting at least `nEv >= nIns` old tokens (`m0 + nIns = m1 + nEv`) guarantees `m1 <= m0 ∧ m1 <= mCap` (`arXiv:2612.04928`)

- **Date (UTC):** 2026-12-04T18:59:43Z
- **Original author(s):** Xiaokun Sun, Shida Wang, Zhou Tao, Xiang Chen, Yalong Guan, Haoke Xiao, Xiangyu Wu, Linli Xu ([arXiv:2612.04928](https://arxiv.org/abs/2612.04928))
- **Contribution:** `contributions/2026-12-04_mem-upd-vid-rl-lean` (#4831)
- **Verification:** Python `0/0/0` (`27f7660bfb38dbcd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Memory-Slot Capacity Invariant proving that starting within capacity `m0 <= mCap`, inserting `nIns` new frame tokens while evicting at least `nEv >= nIns` old tokens (`m0 + nIns = m1 + nEv`) guarantees `m1 <= m0 ∧ m1 <= mCap` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (RL Streaming-Video Memory-Update Slot-Capacity Invariant) (`0/0/0`):** exact arithmetic audit (`27f7660bfb38dbcd`).
