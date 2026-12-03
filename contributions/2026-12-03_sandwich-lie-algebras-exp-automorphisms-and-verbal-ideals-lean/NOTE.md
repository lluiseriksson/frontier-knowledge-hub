# Wilson Conjecture for Omega-Categorical Lie Algebras: 100% Zero-Axiom Lean 4 Characteristic-Free Proof of Lemma lm:verbalvectorspacesareideals via Sandwich Automorphisms

- **Original Paper:** Christian d'Elbée & Gunnar Traustason, [arXiv:2612.00351](https://arxiv.org/abs/2612.00351)
- **Date (UTC):** 2026-12-03T01:47:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ca77e367041698b1`), Lean 4.36.0 `2/2` (**2/2 ZERO AXIOMS `[]`**)
- **Files:** [`src/verify_sandwich_lie_automorphisms.py`](src/verify_sandwich_lie_automorphisms.py), [`lean/SandwichLieAutomorphisms.lean`](lean/SandwichLieAutomorphisms.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Christian d'Elbée and Gunnar Traustason ([arXiv:2612.00351](https://arxiv.org/abs/2612.00351), *Wilson conjecture for omega-categorical Lie algebras, the Kostrikin case*) prove that every omega-categorical `n`-Engel Lie algebra of characteristic `p > n` is nilpotent, starting from `Lemma lm:verbalvectorspacesareideals`: in any sandwich Lie algebra, every `Aut(L)`-invariant vector subspace is an ideal.

## Our Verified Contribution

1. **100% Zero-Axiom (`2/2 []`) Characteristic-Free Proof of `Lemma lm:verbalvectorspacesareideals` (Lean 4):** Over ANY Lie ring `L` of ANY characteristic (even characteristic 2 — ZERO division by 2!), proves with **ZERO axioms (`[]`)**: (a) for EVERY Kostrikin sandwich `c` (`[[x,c],c] = 0` and `[[x,c],[y,c]] = 0`), `φ_c(x) = x + [x, c]` is a bijective Lie ring automorphism with exact two-sided inverse `φ_{-c}`; AND (b) every `Aut(L)`-invariant additive subgroup `V` satisfies `[x, c] = φ_c(x) - x in V` for every sandwich `c`, and hence `[x, y], [y, x] in V` for EVERY `y` in the sandwich span — proving `V` is a two-sided ideal of EVERY sandwich Lie algebra!
2. **27,390-Check Characteristic-2/3/5 Sandwich Automorphism Audit (Python `0/0/0`):** Audits `12,698` Jacobi, `1,482` bijective inverse `φ_{-c} o φ_c = id`, and `13,210` Lie-automorphism checks on `H_3(F_p)` (`p=2,3,5`) and a 5-dim class-2 sandwich Lie algebra over `F_3`.
