# Divergent Subsequence Cesaro Means in Orlicz Spaces: Constructive Lean 4 Universal Cesaro-Mean Sandwich, Universal Quadratic Orlicz Midpoint Jensen Gap & Superadditivity & Zero-Axiom [] Transfer Kernel

- **Original Paper:** Ushangi Goginava, [arXiv:2612.03676](https://arxiv.org/abs/2612.03676)
- **Date (UTC):** 2026-12-03T13:00:00Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`15373eaa12875d90`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_orlicz_cesaro_transfer.py`](src/verify_orlicz_cesaro_transfer.py), [`lean/OrliczCesaroTransfer.lean`](lean/OrliczCesaroTransfer.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ushangi Goginava ([arXiv:2612.03676](https://arxiv.org/abs/2612.03676), *A Transfer Principle for Divergent Subsequence Cesaro Means in Orlicz Spaces*) proves that almost-everywhere Fourier divergence transfers to subsequence Cesaro means within the same Orlicz space L^Phi(T).

## Our Verified Contribution

1. **Universal 3-Term Subsequence Cesaro-Mean Sandwich (`3*m <= a1+a2+a3 <= 3*M`), Universal Orlicz Young-Function Midpoint Jensen Gap `2*(x^2+y^2) - (x+y)^2 = (x-y)^2 >= 0` & Nonnegative Superadditivity (`x^2 + y^2 <= (x+y)^2`) & Zero-Axiom `[]` Cesaro-Orlicz Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively Cesaro averaging bounds and Orlicz convexity.
2. **Incremental Cesaro Recurrence `[2, 7/2, 6, 10]` & Quadratic Orlicz Jensen/Superadditivity Audit (Python `0/0/0`):** certifies exact rational averaging and convexity.
