# Fast-RUA: Post-Training a Real-Time Robot-Use Agent: Constructive Lean 4 Universal Multi-Step Real-Time Deadline Safety proving per-cycle inference time `tInf <= tCtrl` across `S` robot control ticks enforces cumulative real-time compliance `S * tInf <= S * tCtrl` with exact cumulative slack `S * (tCtrl - tInf)`

- **Original Paper:** Yanjiang Guo, Haodong Yan, Zhide Zhong, Tun Ban, Xiang Ji, Chenxin Liu, Yichen Liu, Qingzhou Lu, Yibo Ma, Chengming Shi, Qingyuan Yang, Puzhen Yuan, Shunkai Zhou, Xiang Zhu, Haoang Li, Jianyu Chen, [arXiv:2612.06021](https://arxiv.org/abs/2612.06021)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ceeaaa045874ac79`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fast_rua_rt.py`](src/verify_fast_rua_rt.py), [`lean/FastRuaRt.lean`](lean/FastRuaRt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yanjiang Guo, Haodong Yan, Zhide Zhong, Tun Ban, Xiang Ji, Chenxin Liu, Yichen Liu, Qingzhou Lu, Yibo Ma, Chengming Shi, Qingyuan Yang, Puzhen Yuan, Shunkai Zhou, Xiang Zhu, Haoang Li, Jianyu Chen ([arXiv:2612.06021](https://arxiv.org/abs/2612.06021), *Fast-RUA: Post-Training a Real-Time Robot-Use Agent*) study Fast-RUA: Post-Training a Real-Time Robot-Use Agent.

## Our Verified Contribution

1. **Universal Multi-Step Real-Time Deadline Safety proving per-cycle inference time `tInf <= tCtrl` across `S` robot control ticks enforces cumulative real-time compliance `S * tInf <= S * tCtrl` with exact cumulative slack `S * (tCtrl - tInf)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Fast-RUA Real-Time Robot Control-Period Deadline Conservation) (Python `0/0/0`, `ceeaaa045874ac79`):** exact-Q/integer verification.
