# Sweep #2818 — On-Policy Distillation for Compact VLM Planners in Physical Harnesses: Constructive Lean 4 Universal episode-latency reduction proving distilling a teacher planner (`Lt`) into a faster compact student (`Ls <= Lt`) across `T` decision steps saves exactly `T * (Lt - Ls)` execution time (`arXiv:2612.03077`)

- **Date (UTC):** 2026-12-04T02:34:53Z
- **Original author(s):** Junhong Li, Yifan Niu, Han Xiao, Dongyi Liu, Chen Zhang, Yan Zhou ([arXiv:2612.03077](https://arxiv.org/abs/2612.03077))
- **Contribution:** `contributions/2026-12-03_onpolicy-vlm-lat-red-lean` (#2743)
- **Verification:** Python `0/0/0` (`2fdf9e660750f164`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal episode-latency reduction proving distilling a teacher planner (`Lt`) into a faster compact student (`Ls <= Lt`) across `T` decision steps saves exactly `T * (Lt - Ls)` execution time (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (On-Policy Distilled Compact VLM Planner Episode Latency Savings) (`0/0/0`):** exact arithmetic audit (`2fdf9e660750f164`).
