# Online One-Bit FIR Identification via Sliding-Window VBEM: Constructive Lean 4 Universal O(1) Sliding-Window Sufficient-Statistic Conservation, Universal Jaakkola--Jordan Quadratic Tangent Bound & Zero-Axiom [] VBEM Kernel

- **Original Paper:** Siyuan Ye, Hongwei Wang, Jiacheng He, [arXiv:2612.03839](https://arxiv.org/abs/2612.03839)
- **Date (UTC):** 2026-12-03T13:00:00Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bde0f15823b3be11`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_onebit_fir_sliding_vbem.py`](src/verify_onebit_fir_sliding_vbem.py), [`lean/OnebitFirSlidingVbem.lean`](lean/OnebitFirSlidingVbem.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Siyuan Ye, Hongwei Wang, and Jiacheng He ([arXiv:2612.03839](https://arxiv.org/abs/2612.03839), *Online FIR System Identification from One-Bit Quantized Observations via Sliding-Window Variational Bayesian Expectation-Maximization*) combine recursive sliding-window sufficient statistics with Jaakkola--Jordan quadratic variational bounds.

## Our Verified Contribution

1. **Universal `O(1)` Sliding-Window Sufficient-Statistic Conservation `(x0+x1+x2) + x3 - x0 = x1+x2+x3`, Universal Jaakkola--Jordan Quadratic Variational Tangent Bound `lam*(x^2 - xi^2) - 2*lam*xi*(x - xi) = lam*(x - xi)^2 >= 0` (exact tangent at `x = xi`) & Zero-Axiom `[]` VBEM Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively zero-drift window recursion and variational tangent tightness.
2. **6-Step Streaming Window Sufficient-Statistic Equivalence & 4-Point Jaakkola--Jordan Tangent Audit (Python `0/0/0`):** certifies exact rational online updates.
