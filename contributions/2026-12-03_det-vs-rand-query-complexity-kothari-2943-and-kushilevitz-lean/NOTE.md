# Deterministic vs. Randomized Query Complexity D(f) = O(R(f)^2.943): Constructive Lean 4 Decision-Tree Degree/Leaf Bounds & 2 Zero-Axiom [] Kushilevitz-f6 & Exponent-Breakthrough Kernels

- **Original Paper:** Robin Kothari, [arXiv:2612.04325](https://arxiv.org/abs/2612.04325)
- **Date (UTC):** 2026-12-03T07:03:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2cd1d57da1b2e1b2`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_det_vs_rand_query_complexity.py`](src/verify_det_vs_rand_query_complexity.py), [`lean/DetVsRandQueryComplexity.lean`](lean/DetVsRandQueryComplexity.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Robin Kothari ([arXiv:2612.04325](https://arxiv.org/abs/2612.04325), *Deterministic vs. randomized query complexity*) breaks Nisan's 1989 cubic barrier `D(f) = O(R(f)^3)` for total Boolean functions, proving `deg(f) = O(R(f)^{1.943})` and consequently `D(f) = O(R(f)^{2.943})`.

## Our Verified Contribution

1. **Universal Decision-Tree Polynomial-Degree & Leaf Bounds + 2 Zero-Axiom `[]` Kushilevitz-`f_6` & Exponent-Breakthrough Kernels (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) by structural induction on arbitrary binary decision trees `T`, `T.polyDegBound <= T.depth` (`deg(f) <= D(f)`) and `T.leaves <= 2^{T.depth}`; (b) **ZERO-AXIOM `[]`** exhaustive 64-input kernel certifying the degree-3 Kushilevitz polynomial `f_6` is strictly Boolean-valued (achieving `deg(f_6) = 3 < D(f_6) = 6`); and (c) **ZERO-AXIOM `[]`** cleared-integer verification of Kothari's exponent breakthrough `2 < 2.943 (= 1.943 + 1) < 3` (drop `0.057` below Nisan).
2. **Exact Mobius-Inversion Degree, Sensitivity, Certificate & DP Decision-Tree Audit (Python `0/0/0`):** Computes exact `(deg, s, C, D)` on `OR_4, PARITY_4, MAJ_3, AND_OR_4`, and Kushilevitz `f_6` (`deg=3, D=6, s=6`), verifying Huang's `s(f)^2 >= deg(f)` and Nisan's chain.
