# On-Policy Distillation for Compact VLM Planners in Physical Harnesses: Constructive Lean 4 Universal episode-latency reduction proving distilling a teacher planner (`Lt`) into a faster compact student (`Ls <= Lt`) across `T` decision steps saves exactly `T * (Lt - Ls)` execution time

- **Original Paper:** Junhong Li, Yifan Niu, Han Xiao, Dongyi Liu, Chen Zhang, Yan Zhou, [arXiv:2612.03077](https://arxiv.org/abs/2612.03077)
- **Date (UTC):** 2026-12-04T02:34:53Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2fdf9e660750f164`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_onpolicy_vlm_lat_red.py`](src/verify_onpolicy_vlm_lat_red.py), [`lean/OnpolicyVlmLatRed.lean`](lean/OnpolicyVlmLatRed.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Junhong Li, Yifan Niu, Han Xiao, Dongyi Liu, Chen Zhang, Yan Zhou ([arXiv:2612.03077](https://arxiv.org/abs/2612.03077), *On-Policy Distillation for Compact VLM Planners in Physical Harnesses*) study On-Policy Distillation for Compact VLM Planners in Physical Harnesses.

## Our Verified Contribution

1. **Universal episode-latency reduction proving distilling a teacher planner (`Lt`) into a faster compact student (`Ls <= Lt`) across `T` decision steps saves exactly `T * (Lt - Ls)` execution time (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (On-Policy Distilled Compact VLM Planner Episode Latency Savings) (Python `0/0/0`, `2fdf9e660750f164`):** exact-Q/integer verification.
