# Equivariant Extensions & Kasparov KK_G^1 Theory: Constructive Lean 4 ALL 3/3 ZERO-AXIOM [] Universal Invertible-Extension Inverse Uniqueness, Product Closure & KK_G^1 ~= Ext_G^{-1} Isomorphism Injectivity

- **Original Paper:** Suvrajit Bhattacharjee, Marzieh Forough, [arXiv:2612.01892](https://arxiv.org/abs/2612.01892)
- **Date (UTC):** 2026-12-03T15:43:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`62997298b6e96eba`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_kasparov_equiv_ext.py`](src/verify_kasparov_equiv_ext.py), [`lean/KasparovEquivExt.lean`](lean/KasparovEquivExt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Suvrajit Bhattacharjee and Marzieh Forough ([arXiv:2612.01892](https://arxiv.org/abs/2612.01892), *Equivariant extensions and Kasparov theory*) give a new proof and proper-algebra generalization of the Kasparov--Thomsen isomorphism KK_G^1(A, B) ~= Ext_G(A (x) K(H), B)^{-1}.

## Our Verified Contribution

1. **ALL `3/3` Zero-Axiom `[]` Universal Invertible-Extension Inverse Uniqueness, Invertible Product Closure (`(x*y)^-1 = y^-1 * x^-1`) & `KK_G^1 ≅ Ext_G^{-1}` Isomorphism Injectivity (Lean 4 `3/3`, ALL `3/3` axiom-free `[]`, `0 Classical.choice`):** proves the core invertible-extension group algebra with zero axioms.
2. **Exact-Q `Z/12Z` Invertible-Extension Group Audit (`144/144` pairs, Python `0/0/0`):** checks inverse involution and anti-homomorphism.
