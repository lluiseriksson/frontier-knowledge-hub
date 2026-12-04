# Sweep #4161 — Accelerating Dynamical Systems Simulation via Modified-Equation-Aware Learning: Constructive Lean 4 Universal coarse-integrator speedup proving replacing `2 <= K` fine sub-steps per macro-step with one modified-equation-corrected step over `1 <= N` macro-steps strictly reduces integrator evaluations (`N < N * K`) (`arXiv:2612.01280`)

- **Date (UTC):** 2026-12-04T09:45:27Z
- **Original author(s):** Haotian Jiang, Yue Guo, Aiqing Zhu, Qianxiao Li ([arXiv:2612.01280](https://arxiv.org/abs/2612.01280))
- **Contribution:** `contributions/2026-12-04_mod-eq-dyn-step-lean` (#4061)
- **Verification:** Python `0/0/0` (`8c7d8c2cf74fb195`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal coarse-integrator speedup proving replacing `2 <= K` fine sub-steps per macro-step with one modified-equation-corrected step over `1 <= N` macro-steps strictly reduces integrator evaluations (`N < N * K`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Modified-Equation-Aware Dynamical Simulation Coarse-Step Speedup) (`0/0/0`):** exact arithmetic audit (`8c7d8c2cf74fb195`).
