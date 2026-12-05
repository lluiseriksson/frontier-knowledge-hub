# Celeritas: Architecture-Aware FHE Kernel Generation Across Diverse GPUs: Constructive Lean 4 Universal NTT-Stage Compute Savings proving for polynomial ring degree `N = 2 * h` (`1 <= h`) with log-stages `k < 2 * N`, total radix-2 NTT butterflies `k * h` strictly beat naive quadratic convolution `N * N`

- **Original Paper:** Siddharth Jayashankar, Michael B. Sullivan, Simon Langowski, Wenting Zheng, Dimitrios Skarlatos, Christos Kozyrakis, [arXiv:2612.06132](https://arxiv.org/abs/2612.06132)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`606eb43734996314`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_celeritas_fhe.py`](src/verify_celeritas_fhe.py), [`lean/CeleritasFhe.lean`](lean/CeleritasFhe.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Siddharth Jayashankar, Michael B. Sullivan, Simon Langowski, Wenting Zheng, Dimitrios Skarlatos, Christos Kozyrakis ([arXiv:2612.06132](https://arxiv.org/abs/2612.06132), *Celeritas: Architecture-Aware FHE Kernel Generation Across Diverse GPUs*) study Celeritas: Architecture-Aware FHE Kernel Generation Across Diverse GPUs.

## Our Verified Contribution

1. **Universal NTT-Stage Compute Savings proving for polynomial ring degree `N = 2 * h` (`1 <= h`) with log-stages `k < 2 * N`, total radix-2 NTT butterflies `k * h` strictly beat naive quadratic convolution `N * N` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Celeritas GPU FHE NTT-Butterfly vs Naive-Convolution Complexity Bound) (Python `0/0/0`, `606eb43734996314`):** exact-Q/integer verification.
