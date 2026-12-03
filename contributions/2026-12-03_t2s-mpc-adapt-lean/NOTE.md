# T2S-MPC: Real-Time Online Adaptive Model Predictive Control for Continuously Changing Dynamics: Constructive Lean 4 Universal online-adaptation quadratic-cost reduction theorem (`es = ea + d`, `d > 0`)

- **Original Paper:** Zeyu Shen, Shiji Peng, Enrique Mallada, Zhuoyuan Wang, Laixi Shi, [arXiv:2612.03242](https://arxiv.org/abs/2612.03242)
- **Date (UTC):** 2026-12-03T22:41:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fe12440d6ef6a1f3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_t2s_mpc_adapt.py`](src/verify_t2s_mpc_adapt.py), [`lean/T2sMpcAdapt.lean`](lean/T2sMpcAdapt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zeyu Shen, Shiji Peng, Enrique Mallada, Zhuoyuan Wang, Laixi Shi ([arXiv:2612.03242](https://arxiv.org/abs/2612.03242), *T2S-MPC: Real-Time Online Adaptive Model Predictive Control for Continuously Changing Dynamics*) study T2S-MPC: Real-Time Online Adaptive Model Predictive Control for Continuously Changing Dynamics.

## Our Verified Contribution

1. **Universal online-adaptation quadratic-cost reduction theorem (`es = ea + d`, `d > 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (`T2S-MPC` Real-Time Online Adaptive MPC: Quadratic Mismatch Reduction) (Python `0/0/0`, `fe12440d6ef6a1f3`):** exact-Q/integer verification.
