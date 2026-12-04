# Simulate, Render, Measure: A Video Generation Agent That Measures Its Own Physics: Constructive Lean 4 Universal kinematic-fidelity symmetry proving rendered-vs-simulated acceleration error stays within symmetric tolerance `-tol <= a_ren - a_sim <= tol` IFF `a_sim - tol <= a_ren <= a_sim + tol`

- **Original Paper:** Xin Li, Yuchen Xie, Hao Jiang, Wei Chow, Jia-Wang Bian, Chau Yuen, [arXiv:2612.03471](https://arxiv.org/abs/2612.03471)
- **Date (UTC):** 2026-12-04T04:51:01Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1ad1ffaf67ff7b0d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_physvideo_sim_m.py`](src/verify_physvideo_sim_m.py), [`lean/PhysvideoSimM.lean`](lean/PhysvideoSimM.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xin Li, Yuchen Xie, Hao Jiang, Wei Chow, Jia-Wang Bian, Chau Yuen ([arXiv:2612.03471](https://arxiv.org/abs/2612.03471), *Simulate, Render, Measure: A Video Generation Agent That Measures Its Own Physics*) study Simulate, Render, Measure: A Video Generation Agent That Measures Its Own Physics.

## Our Verified Contribution

1. **Universal kinematic-fidelity symmetry proving rendered-vs-simulated acceleration error stays within symmetric tolerance `-tol <= a_ren - a_sim <= tol` IFF `a_sim - tol <= a_ren <= a_sim + tol` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PhysVideo Closed-Loop Simulation-vs-Rendered Physics Envelope Certificate) (Python `0/0/0`, `1ad1ffaf67ff7b0d`):** exact-Q/integer verification.
