# Sweep #5623 — Fast-RUA: Post-Training a Real-Time Robot-Use Agent: Constructive Lean 4 Universal Multi-Step Real-Time Deadline Safety proving per-cycle inference time `tInf <= tCtrl` across `S` robot control ticks enforces cumulative real-time compliance `S * tInf <= S * tCtrl` with exact cumulative slack `S * (tCtrl - tInf)` (`arXiv:2612.06021`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Yanjiang Guo, Haodong Yan, Zhide Zhong, Tun Ban, Xiang Ji, Chenxin Liu, Yichen Liu, Qingzhou Lu, Yibo Ma, Chengming Shi, Qingyuan Yang, Puzhen Yuan, Shunkai Zhou, Xiang Zhu, Haoang Li, Jianyu Chen ([arXiv:2612.06021](https://arxiv.org/abs/2612.06021))
- **Contribution:** `contributions/2026-12-04_fast-rua-rt-lean` (#5459)
- **Verification:** Python `0/0/0` (`ceeaaa045874ac79`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Multi-Step Real-Time Deadline Safety proving per-cycle inference time `tInf <= tCtrl` across `S` robot control ticks enforces cumulative real-time compliance `S * tInf <= S * tCtrl` with exact cumulative slack `S * (tCtrl - tInf)` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Fast-RUA Real-Time Robot Control-Period Deadline Conservation) (`0/0/0`):** exact arithmetic audit (`ceeaaa045874ac79`).
