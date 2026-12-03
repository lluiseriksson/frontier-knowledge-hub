# Sharp 1/3 Comparison of Subentropy & Linear-Entropy Gaps: Constructive Lean 4 Product-State Equality Characterization, Pure-State Gap & Exact I/2 otimes I/2 Saturation (1/12)/(1/4) = 1/3 Audit

- **Original Paper:** Lin Zhang, Wenlin Zhang & Haobo Ma, [arXiv:2611.35714](https://arxiv.org/abs/2611.35714)
- **Date (UTC):** 2026-12-03T07:03:04Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cc1997a2bba067f9`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_subentropy_linear_entropy_gap.py`](src/verify_subentropy_linear_entropy_gap.py), [`lean/SubentropyLinearEntropyGap.lean`](lean/SubentropyLinearEntropyGap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lin Zhang, Wenlin Zhang, and Haobo Ma ([arXiv:2611.35714](https://arxiv.org/abs/2611.35714), *A sharp comparison of subentropy and linear-entropy gaps*) prove that for every multipartite quantum state, the subentropy subadditivity gap is at least `1/3` of the linear-entropy subadditivity gap, with optimal constant `1/3` and equality iff the state is a product state with at most one mixed factor.

## Our Verified Contribution

1. **Universal Product-State Equality Characterization, Pure-State Linear-Entropy Gap & Zero-Axiom `[]` Bell-State `> 1/3` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) universal cleared product-state linear-entropy gap identity `D^2 * Delta_L(A otimes B) = (D - p_A)*(D - p_B)`, vanishing IF AND ONLY IF `p_A = D` or `p_B = D` (at most one mixed factor!); (b) universal pure bipartite linear-entropy formula `2*k*(D - k) >= 0`; and (c) **ZERO-AXIOM `[]`** exact Pade verification that `|Phi^+>` satisfies `Delta_Q = 2*ln(2) - 1 > 469/1215 > 1/3`.
2. **Exact Algebraic Saturation `Delta_Q(I/2 otimes I/2) / Delta_L(I/2 otimes I/2) = (1/12)/(1/4) = 1/3` & 25-Product Audit (Python `0/0/0`):** Shows `ln(2)` cancels identically on `I/2 otimes I/2 = I/4`, giving EXACT rational ratio `(1/12)/(1/4) = 1/3` (matching optimal constant `1/3` on the nose!), backed by 25 exact product checks and rational `ln`-bracketed subentropy evaluations.
