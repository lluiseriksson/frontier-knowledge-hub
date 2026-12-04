# Sweep #4727 — GFortran and ifx SIMD Performance on Intel Tiger Lake: Constructive Lean 4 Universal SIMD Register-Width Dominance proving packing `lanes >= 2` elements of width `bits >= 1` strictly increases vector throughput per instruction (`bits < lanes * bits`) (`arXiv:2612.04381`)

- **Date (UTC):** 2026-12-04T18:58:13Z
- **Original author(s):** Suwesh Prasad Sah ([arXiv:2612.04381](https://arxiv.org/abs/2612.04381))
- **Contribution:** `contributions/2026-12-04_gfortran-simd-tl-lean` (#4581)
- **Verification:** Python `0/0/0` (`2088451536d3547e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal SIMD Register-Width Dominance proving packing `lanes >= 2` elements of width `bits >= 1` strictly increases vector throughput per instruction (`bits < lanes * bits`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Intel Tiger Lake AVX-512 SIMD Vector-Lane Width Identity) (`0/0/0`):** exact arithmetic audit (`2088451536d3547e`).
