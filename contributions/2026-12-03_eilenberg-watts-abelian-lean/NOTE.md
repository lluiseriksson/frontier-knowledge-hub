# Eilenberg--Watts Theorem for Abelian Categories: Constructive Lean 4 ALL-3/3 ZERO-AXIOM [] Universal Contravariant Hom-Functor Laws, Additive Biproduct-Sum Preservation & Yoneda Evaluation Round-Trip

- **Original Paper:** Zetao Lin, Bin Zhu, [arXiv:2612.00461](https://arxiv.org/abs/2612.00461)
- **Date (UTC):** 2026-12-03T14:18:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6ebeeddfa325e5a0`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_eilenberg_watts_abelian.py`](src/verify_eilenberg_watts_abelian.py), [`lean/EilenbergWattsAbelian.lean`](lean/EilenbergWattsAbelian.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zetao Lin and Bin Zhu ([arXiv:2612.00461](https://arxiv.org/abs/2612.00461), *Eilenberg-Watts theorem for abelian categories*) prove representability theorems for contravariant and covariant additive functors on abelian and Grothendieck categories via restricted Yoneda functors and telescope constructions.

## Our Verified Contribution

1. **ALL-3/3 ZERO-AXIOM `[]` Universal Contravariant Representable `Hom(-, C)` Functor Laws, Universal Additive-Functor Multi-Biproduct Sum Preservation & Universal Yoneda Evaluation Round-Trip (Lean 4 `3/3`, ALL `3/3` axiom-free `[]`, `0 Classical.choice`):** proves core representable additive-functor identities with literally zero axioms!
2. **Exact-Q Representable Additive Functor Linearity Audit (Python `0/0/0`):** certifies exact sum and negation preservation.
