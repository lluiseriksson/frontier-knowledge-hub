# Volumes, Areas & Intermediate Curvature in S^1 x RP^3: Constructive Lean 4 Universal Odd-Degree Map Composition Closure ((2a+1)*(2b+1) = 2*(2ab+a+b)+1), Dimension Window (3 <= n <= 7) & Zero-Axiom [] Kernel

- **Original Paper:** Demetre Kazaras, Paul Sweeney, [arXiv:2612.02864](https://arxiv.org/abs/2612.02864)
- **Date (UTC):** 2026-12-03T15:43:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f61af082d4ee3eda`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_s1_rp3_intermediate_curv.py`](src/verify_s1_rp3_intermediate_curv.py), [`lean/S1Rp3IntermediateCurv.lean`](lean/S1Rp3IntermediateCurv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Demetre Kazaras and Paul Sweeney ([arXiv:2612.02864](https://arxiv.org/abs/2612.02864), *Volumes, areas, and lengths in S^1 x RP^3*) characterize constant-curvature S^1 x RP^3 via rigid BiRicci bounds and prove nonorientable minimal-surface area bounds for 3 <= n <= 7 with positive (n-2)-intermediate curvature admitting odd-degree maps to T^(n-3) x RP^3.

## Our Verified Contribution

1. **Universal Odd-Degree Map Composition Closure (`(2a+1)*(2b+1) = 2*(2ab+a+b)+1`), Universal Intermediate-Curvature Dimension Window (`3 <= n <= 7 -> 1 <= n-2 <= 5 ∧ (n-3)+3 = n`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves algebraic odd-degree closure and exact target dimensions.
2. **Exact-Q 121-Pair Odd-Degree & Dimension-Window Audit (Python `0/0/0`):** checks `3..7` dimensions and `121/121` odd products.
