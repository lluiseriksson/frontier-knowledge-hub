# ARLIFT: Training-Free Resolution Extrapolation for Few-Step Autoregressive Video Generation: Constructive Lean 4 Universal resolution-extrapolation area law proving scaling height `H` and width `W` by factor `s` scales pixel token count by exact `s * s` (`(s * H) * (s * W) = (s * s) * (H * W)`)

- **Original Paper:** Gezhi Zhu, Xuemei Zhou, Teng Long, Vincent Tao Hu, [arXiv:2612.01190](https://arxiv.org/abs/2612.01190)
- **Date (UTC):** 2026-12-04T09:45:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bc7ad66fd86e1b73`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_arlift_res_extrap.py`](src/verify_arlift_res_extrap.py), [`lean/ArliftResExtrap.lean`](lean/ArliftResExtrap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Gezhi Zhu, Xuemei Zhou, Teng Long, Vincent Tao Hu ([arXiv:2612.01190](https://arxiv.org/abs/2612.01190), *ARLIFT: Training-Free Resolution Extrapolation for Few-Step Autoregressive Video Generation*) study ARLIFT: Training-Free Resolution Extrapolation for Few-Step Autoregressive Video Generation.

## Our Verified Contribution

1. **Universal resolution-extrapolation area law proving scaling height `H` and width `W` by factor `s` scales pixel token count by exact `s * s` (`(s * H) * (s * W) = (s * s) * (H * W)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ARLIFT Video Resolution-Extrapolation Quadratic Area Identity) (Python `0/0/0`, `bc7ad66fd86e1b73`):** exact-Q/integer verification.
