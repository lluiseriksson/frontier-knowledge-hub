# Essential Dimension of Simple Algebras in Characteristic p: Exact Char-2 Pfister Drop (3*2^{2n-4}), Exponent-2/4 Inversion & Corollary values Cert in Lean 4

- **Original Paper:** Sanghoon Baek, [arXiv:2612.02046](https://arxiv.org/abs/2612.02046)
- **Date (UTC):** 2026-12-03T00:04:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f75b2c7a39eb9d5e`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `1` axiom-free)
- **Files:** [`src/verify_essential_dim_simple_algebras.py`](src/verify_essential_dim_simple_algebras.py), [`lean/EssentialDimSimpleAlgebras.lean`](lean/EssentialDimSimpleAlgebras.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sanghoon Baek ([arXiv:2612.02046](https://arxiv.org/abs/2612.02046), *Essential dimension of simple algebras in characteristic `p`*) proves Theorem `main` giving the exact `p`-essential dimension `ed_p(Alg(p^n, p^m)) = p^{2n-2} + p^{n-m}` for `(p, m) != (2, 1)` and `2^{2n-4} + 2^{n-1}` for `(p, m) = (2, 1)` (`1 <= m <= n`, `n >= 2`), deducing `ed_p(PGL(p^n)) = p^{2n-2} + 1` and Corollary `values` (`ed_2(PGL(4)) = 5`, `ed_2(Alg(8,2)) = 8`).

## Our Verified Contribution

1. **Exact Char-2 Drop, Strict Exponent-2/4 Inversion & Antitonicity Proofs (Lean 4):** Formalizes `edP p n m` from Theorem `main`, proves `edP p n n = p^{2n-2} + 1` for ALL `p` and `n >= 2`, proves the exact characteristic-2 drop `(2^{2n-2} + 2^{n-1}) - edP 2 n 1 = 3 * 2^{2n-4}`, proves the **strict characteristic-2 exponent inversion** `edP 2 n 1 < edP 2 n 2` (by exact margin `3 * 2^{2n-4} - 2^{n-2} > 0` for ALL `n >= 2`, contrasting with antitonicity `edP p n m2 <= edP p n m1` outside `(2, 1)`!), and certifies `Corollary values` with zero axioms.
2. **70-Triple Prime Grid & Quiver/Pairs Bound Audit (Python `0/0/0`):** Audits all `70` `(p, n, m)` triples (`p in {2,3,5,7,11}`, `n = 2..5`, `1 <= m <= n`), verifying Proposition `quiver` upper-bound matching at `m = n`, Proposition `pairs` lower-bound witnesses, and exact char-2 inversion gaps.
