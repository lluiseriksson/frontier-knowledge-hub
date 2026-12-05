# Sweep #5672 — Celeritas: Architecture-Aware FHE Kernel Generation Across Diverse GPUs: Constructive Lean 4 Universal NTT-Stage Compute Savings proving for polynomial ring degree `N = 2 * h` (`1 <= h`) with log-stages `k < 2 * N`, total radix-2 NTT butterflies `k * h` strictly beat naive quadratic convolution `N * N` (`arXiv:2612.06132`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Siddharth Jayashankar, Michael B. Sullivan, Simon Langowski, Wenting Zheng, Dimitrios Skarlatos, Christos Kozyrakis ([arXiv:2612.06132](https://arxiv.org/abs/2612.06132))
- **Contribution:** `contributions/2026-12-04_celeritas-fhe-lean` (#5496)
- **Verification:** Python `0/0/0` (`606eb43734996314`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal NTT-Stage Compute Savings proving for polynomial ring degree `N = 2 * h` (`1 <= h`) with log-stages `k < 2 * N`, total radix-2 NTT butterflies `k * h` strictly beat naive quadratic convolution `N * N` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Celeritas GPU FHE NTT-Butterfly vs Naive-Convolution Complexity Bound) (`0/0/0`):** exact arithmetic audit (`606eb43734996314`).
