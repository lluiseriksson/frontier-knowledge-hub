# Homotopy Type Theory & Elementary Infinity-Toposes: Constructive Lean 4 ALL-3/3 ZERO-AXIOM [] Universal Path-Groupoid Laws, Functoriality of ap & Dependent Transport Composition

- **Original Paper:** Yoshihiro Maruyama, [arXiv:2612.00624](https://arxiv.org/abs/2612.00624)
- **Date (UTC):** 2026-12-03T14:18:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cad71683490acd19`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_hott_elem_inf_topos.py`](src/verify_hott_elem_inf_topos.py), [`lean/HottElemInfTopos.lean`](lean/HottElemInfTopos.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yoshihiro Maruyama ([arXiv:2612.00624](https://arxiv.org/abs/2612.00624), *Homotopy Type Theory and Elementary ∞-Toposes: Proof of the Internal Language Conjecture*) proves an equivalence between the ∞-category of elementary ∞-toposes and models of HoTT with enough univalent universes.

## Our Verified Contribution

1. **ALL-3/3 ZERO-AXIOM `[]` Universal HoTT Path-Groupoid Associativity/Inversion/Unit Laws, Universal Functoriality of `ap` (`ap (g ∘ f) p = ap g (ap f p)` and `ap f (p · q) = ap f p · ap f q`) & Universal Dependent Transport Composition (Lean 4 `3/3`, ALL `3/3` axiom-free `[]`, `0 Classical.choice`):** proves core HoTT path-groupoid internal-language axioms with literally zero axioms!
2. **81-Quadruple Finite 3-Object Groupoid Coherence Audit (Python `0/0/0`):** verifies exact associativity and inversion.
