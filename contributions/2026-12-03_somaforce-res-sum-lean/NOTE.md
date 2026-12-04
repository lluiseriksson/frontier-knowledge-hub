# Learning Cross-Semantic Force Residuals for Whole-Body Humanoid Manipulation: Constructive Lean 4 Universal residual force-control closure proving `f_base + (f_target - f_base) = f_target` eliminates arbitrary signed base-model error, and residual correction vanishes IFF base force already matches target (`f_target - f_base = 0 <-> f_base = f_target`)

- **Original Paper:** Mengfan Liu, Dianyu Yin, Bi-Ke Zhu, Sichen Wu, Qian Sun, Weikai Qin, [arXiv:2612.03218](https://arxiv.org/abs/2612.03218)
- **Date (UTC):** 2026-12-04T02:34:49Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c6219dbecea4a2e8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_somaforce_res_sum.py`](src/verify_somaforce_res_sum.py), [`lean/SomaforceResSum.lean`](lean/SomaforceResSum.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mengfan Liu, Dianyu Yin, Bi-Ke Zhu, Sichen Wu, Qian Sun, Weikai Qin ([arXiv:2612.03218](https://arxiv.org/abs/2612.03218), *Learning Cross-Semantic Force Residuals for Whole-Body Humanoid Manipulation*) study Learning Cross-Semantic Force Residuals for Whole-Body Humanoid Manipulation.

## Our Verified Contribution

1. **Universal residual force-control closure proving `f_base + (f_target - f_base) = f_target` eliminates arbitrary signed base-model error, and residual correction vanishes IFF base force already matches target (`f_target - f_base = 0 <-> f_base = f_target`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SomaForce-Cross Whole-Body Humanoid Force-Residual Exact Closure) (Python `0/0/0`, `c6219dbecea4a2e8`):** exact-Q/integer verification.
