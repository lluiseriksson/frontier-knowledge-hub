# Holder Regularity for Parabolic p-Laplace Systems: Constructive Lean 4 Universal Sharp p=4 Quantitative Monotonicity-Coercivity Identity 4(a^3 - b^3)(a - b) - (a - b)^4 = 3((a-b)(a+b))^2 >= 0 & Zero-Axiom [] Sharpness Kernel

- **Original Paper:** Yan Li, Zhiwen Zhao, [arXiv:2612.04064](https://arxiv.org/abs/2612.04064)
- **Date (UTC):** 2026-12-03T11:43:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`735007a7ab44ed16`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_parabolic_plaplace_coercivity.py`](src/verify_parabolic_plaplace_coercivity.py), [`lean/ParabolicPLaplaceCoercivity.lean`](lean/ParabolicPLaplaceCoercivity.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yan Li and Zhiwen Zhao ([arXiv:2612.04064](https://arxiv.org/abs/2612.04064), *Hölder regularity for parabolic p-Laplace systems with finitely integrable forcing*) establish local Hölder regularity for weak solutions of parabolic `p`-Laplace systems across both singular and degenerate regimes.

## Our Verified Contribution

1. **Universal Sharp Degenerate `p = 4` `p`-Laplacian Quantitative Coercivity Identity `4*(a^3 - b^3)*(a - b) - (a - b)^4 = 3*((a - b)*(a + b))^2 >= 0` (proving exact constant `c_4 = 1/4` attained at `a = -b`), Universal Cleared Hölder Conjugacy & Zero-Axiom `[]` Sharpness Witness Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the sharp algebraic monotonicity backbone of degenerate `p`-Laplace regularity.
2. **35-Pair `p = 4` Coercivity Grid, Singular/Degenerate Hölder Conjugate Pairs & Intrinsic Parabolic Scaling Audit (Python `0/0/0`):** certifies exact quantitative coercivity.
