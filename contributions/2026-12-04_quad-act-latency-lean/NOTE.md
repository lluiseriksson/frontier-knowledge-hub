# Diagnosing and Characterizing Actuator Latency and Estimation Mismatch in Low-Cost Servo-Actuated Quadruped Locomotion: Constructive Lean 4 Universal control-loop latency identity proving cumulative gait-cycle delay across `N` servo steps equals exact sum of actuator-lag and state-estimation-mismatch totals (`N * (dAct + dEst) = N * dAct + N * dEst`)

- **Original Paper:** Chaitanya Parate, Akash Kumar, Jagadeesh Kadiyam, [arXiv:2612.01882](https://arxiv.org/abs/2612.01882)
- **Date (UTC):** 2026-12-04T09:44:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2716d3108c8a31b1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_quad_act_latency.py`](src/verify_quad_act_latency.py), [`lean/QuadActLatency.lean`](lean/QuadActLatency.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chaitanya Parate, Akash Kumar, Jagadeesh Kadiyam ([arXiv:2612.01882](https://arxiv.org/abs/2612.01882), *Diagnosing and Characterizing Actuator Latency and Estimation Mismatch in Low-Cost Servo-Actuated Quadruped Locomotion*) study Diagnosing and Characterizing Actuator Latency and Estimation Mismatch in Low-Cost Servo-Actuated Quadruped Locomotion.

## Our Verified Contribution

1. **Universal control-loop latency identity proving cumulative gait-cycle delay across `N` servo steps equals exact sum of actuator-lag and state-estimation-mismatch totals (`N * (dAct + dEst) = N * dAct + N * dEst`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Quadruped Servo Actuator Latency & Estimation Mismatch Additivity) (Python `0/0/0`, `2716d3108c8a31b1`):** exact-Q/integer verification.
