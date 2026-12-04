# Accelerating Dynamical Systems Simulation via Modified-Equation-Aware Learning: Constructive Lean 4 Universal coarse-integrator speedup proving replacing `2 <= K` fine sub-steps per macro-step with one modified-equation-corrected step over `1 <= N` macro-steps strictly reduces integrator evaluations (`N < N * K`)

- **Original Paper:** Haotian Jiang, Yue Guo, Aiqing Zhu, Qianxiao Li, [arXiv:2612.01280](https://arxiv.org/abs/2612.01280)
- **Date (UTC):** 2026-12-04T09:45:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8c7d8c2cf74fb195`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mod_eq_dyn_step.py`](src/verify_mod_eq_dyn_step.py), [`lean/ModEqDynStep.lean`](lean/ModEqDynStep.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haotian Jiang, Yue Guo, Aiqing Zhu, Qianxiao Li ([arXiv:2612.01280](https://arxiv.org/abs/2612.01280), *Accelerating Dynamical Systems Simulation via Modified-Equation-Aware Learning*) study Accelerating Dynamical Systems Simulation via Modified-Equation-Aware Learning.

## Our Verified Contribution

1. **Universal coarse-integrator speedup proving replacing `2 <= K` fine sub-steps per macro-step with one modified-equation-corrected step over `1 <= N` macro-steps strictly reduces integrator evaluations (`N < N * K`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Modified-Equation-Aware Dynamical Simulation Coarse-Step Speedup) (Python `0/0/0`, `8c7d8c2cf74fb195`):** exact-Q/integer verification.
