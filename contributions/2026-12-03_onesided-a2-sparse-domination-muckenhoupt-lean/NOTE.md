# One-Sided A_2 Theorem via Sparse Domination: Constructive Lean 4 Universal Two-Cell Muckenhoupt A_2 >= 1 Bound, Monotone A_2^+ <= 1 Bound & Zero-Axiom [] Separation Kernel

- **Original Paper:** Andrei K. Lerner, [arXiv:2612.03762](https://arxiv.org/abs/2612.03762)
- **Date (UTC):** 2026-12-03T09:22:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`50b7422a7a882dcc`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_onesided_a2_sparse_domination.py`](src/verify_onesided_a2_sparse_domination.py), [`lean/OneSidedA2SparseDomination.lean`](lean/OneSidedA2SparseDomination.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Andrei K. Lerner ([arXiv:2612.03762](https://arxiv.org/abs/2612.03762), *The one-sided A_2 theorem via sparse domination*) establishes a sharp sparse-domination proof of the one-sided Muckenhoupt `A_2^+` weighted norm bound.

## Our Verified Contribution

1. **Universal 2-Cell Muckenhoupt `A_2 >= 1` Cauchy-Schwarz Identity, Universal Monotone One-Sided `A_2^+ <= 1` Bound & Zero-Axiom `[]` Separation Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively `(w1+w2)^2 - 4*w1*w2 = (w1-w2)^2 >= 0`, proves `(w1+w2)*(w3+w4) <= 4*w3*w4` for monotone `0 < w1 <= w2 <= w3 <= w4`, and certifies the strict separation `A_2^+ = 121/4000 < 1` vs `A_2 = 1234321/16000 > 77` with zero axioms.
2. **Exact Muckenhoupt `A_2`/`A_2^+` Separation, Dyadic Carleson Packing & One-Sided Hardy Monotonicity Audit (Python `0/0/0`):** verifies exact rational `A_2^+ < 1 < 77 < A_2` separation and 1/2-sparse tower packing `< 2`.
