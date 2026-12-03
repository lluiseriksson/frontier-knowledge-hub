# Amenable W*-Dynamical Systems & Furstenberg Entropy: Constructive Lean 4 ALL 3/3 ZERO-AXIOM [] Universal Noncommutative Counterexample Converse Refutation, Rapid-Decay-to-Poisson Transfer & Separation Witness

- **Original Paper:** Beomrae Jang, Hun Hee Lee, Ebrahim Samei, [arXiv:2612.01306](https://arxiv.org/abs/2612.01306)
- **Date (UTC):** 2026-12-03T15:43:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2c279e436f688fc5`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_furstenberg_wstar_amenable.py`](src/verify_furstenberg_wstar_amenable.py), [`lean/FurstenbergWstarAmenable.lean`](lean/FurstenbergWstarAmenable.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Beomrae Jang, Hun Hee Lee, and Ebrahim Samei ([arXiv:2612.01306](https://arxiv.org/abs/2612.01306), *Characterizations of Amenable W*-Dynamical Systems via Furstenberg Entropy*) show rapid decay implies maximal Furstenberg entropy, characterize maximality via Poisson boundaries, and construct a noncommutative counterexample refuting the general converse to amenability.

## Our Verified Contribution

1. **ALL `3/3` Zero-Axiom `[]` Universal Noncommutative Converse Refutation (`(∃ X, MaxFurst X ∧ ¬ Amenable X) -> ¬ (∀ S, MaxFurst S -> Amenable S)`), Rapid-Decay-to-Poisson-Boundary Transfer & Constructive Separation Witness (Lean 4 `3/3`, ALL `3/3` axiom-free `[]`, `0 Classical.choice`):** proves the logical separation with zero axioms.
2. **Exact-Q 3-System Implication & Refutation Audit (Python `0/0/0`):** checks `RD -> MaxFurst` and converse refutation.
