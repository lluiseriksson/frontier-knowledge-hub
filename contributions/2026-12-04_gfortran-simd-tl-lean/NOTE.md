# GFortran and ifx SIMD Performance on Intel Tiger Lake: Constructive Lean 4 Universal SIMD Register-Width Dominance proving packing `lanes >= 2` elements of width `bits >= 1` strictly increases vector throughput per instruction (`bits < lanes * bits`)

- **Original Paper:** Suwesh Prasad Sah, [arXiv:2612.04381](https://arxiv.org/abs/2612.04381)
- **Date (UTC):** 2026-12-04T18:58:13Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2088451536d3547e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gfortran_simd_tl.py`](src/verify_gfortran_simd_tl.py), [`lean/GfortranSimdTl.lean`](lean/GfortranSimdTl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Suwesh Prasad Sah ([arXiv:2612.04381](https://arxiv.org/abs/2612.04381), *GFortran and ifx SIMD Performance on Intel Tiger Lake*) study GFortran and ifx SIMD Performance on Intel Tiger Lake.

## Our Verified Contribution

1. **Universal SIMD Register-Width Dominance proving packing `lanes >= 2` elements of width `bits >= 1` strictly increases vector throughput per instruction (`bits < lanes * bits`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Intel Tiger Lake AVX-512 SIMD Vector-Lane Width Identity) (Python `0/0/0`, `2088451536d3547e`):** exact-Q/integer verification.
