# PersonaRobotBench: A Benchmark for User-Preference Inference and Personalized Robot Execution: Constructive Lean 4 Universal personalization gain proving inferring user preferences that raise per-task utility (`uDef < uPref`) across `1 <= N` household robot tasks strictly increases cumulative user satisfaction (`N * uDef < N * uPref`)

- **Original Paper:** Haodi Hu, Haichao Zhang, Cong Wang, Zongtan Li, Qisen Cheng, Zhiwen Qiu, [arXiv:2612.01475](https://arxiv.org/abs/2612.01475)
- **Date (UTC):** 2026-12-04T09:45:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`74359dbe2c222701`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_personarobot_pref.py`](src/verify_personarobot_pref.py), [`lean/PersonarobotPref.lean`](lean/PersonarobotPref.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haodi Hu, Haichao Zhang, Cong Wang, Zongtan Li, Qisen Cheng, Zhiwen Qiu ([arXiv:2612.01475](https://arxiv.org/abs/2612.01475), *PersonaRobotBench: A Benchmark for User-Preference Inference and Personalized Robot Execution*) study PersonaRobotBench: A Benchmark for User-Preference Inference and Personalized Robot Execution.

## Our Verified Contribution

1. **Universal personalization gain proving inferring user preferences that raise per-task utility (`uDef < uPref`) across `1 <= N` household robot tasks strictly increases cumulative user satisfaction (`N * uDef < N * uPref`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PersonaRobotBench Personalized-Execution Utility Dominance) (Python `0/0/0`, `74359dbe2c222701`):** exact-Q/integer verification.
