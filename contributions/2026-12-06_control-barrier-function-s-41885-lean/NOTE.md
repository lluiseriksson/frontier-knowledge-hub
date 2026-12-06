# Control Barrier Function Synthesis for Differential-Algebraic Systems: Constructive Lean 4 Feedback Control Lyapunov-Energy Split

- **Original Paper:** Hongchao Zhang, Mohamad H. Kazma, Ben Wooding et al., [arXiv:2611.41885](https://arxiv.org/abs/2611.41885)
- **Date (UTC):** 2026-12-06T08:39:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b0d8551b003bf856`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_control_barrier_function_s_41885.py`](src/verify_control_barrier_function_s_41885.py), [`lean/ControlBarrierFunctionS41885.lean`](lean/ControlBarrierFunctionS41885.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hongchao Zhang, Mohamad H. Kazma, Ben Wooding et al. ([arXiv:2611.41885](https://arxiv.org/abs/2611.41885), *Control Barrier Function Synthesis for Differential-Algebraic Systems*) present results in eess.SY.

## Our Verified Contribution

1. **Universal Feedback Control Lyapunov-Energy Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `b0d8551b003bf856`):** exact rational/integer verification.
