# Centralizers in Free Group Algebras (The Curve Is Always a Line): Zero-Axiom [] Lean 4 Centralizer Subring Closure, Bi-Ordered Leading-Term Uniqueness & Laurent Spread Rigidity

- **Original Paper:** Alexei G. Myasnikov & Nikita A. Miasnikov, [arXiv:2612.02789](https://arxiv.org/abs/2612.02789)
- **Date (UTC):** 2026-12-03T04:38:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7676ff59676832c6`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_free_group_algebra_centralizers.py`](src/verify_free_group_algebra_centralizers.py), [`lean/FreeGroupAlgebraCentralizers.lean`](lean/FreeGroupAlgebraCentralizers.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alexei G. Myasnikov and Nikita A. Miasnikov ([arXiv:2612.02789](https://arxiv.org/abs/2612.02789), *Centralizers in free group algebras: the curve is always a line*) prove that for any field `k` and free group `F`, the centralizer `C(u)` of a non-scalar element `u in kF` not supported on a cyclic subgroup is always isomorphic to the polynomial ring `k[t]` (settling the 2016 curve question via firs and Gauss's lemma for bi-ordered groups).

## Our Verified Contribution

1. **Zero-Axiom `[]` Centralizer Subring Closure, Bi-Ordered Leading-Term Uniqueness & Laurent Spread Rigidity (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) **ZERO-AXIOM `[]`** universal centralizer subring closure in ANY associative ring `R` (`0, 1, u in C(u)` and closure under `+` and `*`); (b) **ZERO-AXIOM `[]`** exact bi-ordered group leading-term uniqueness (`a <= aMax`, `b <= bMax`, one strict -> `a*b < aMax*bMax`, the zero-divisor-free engine behind bi-ordered Gauss's lemma!); and (c) exact Laurent support-spread additivity `spread(f*g) = spread(f) + spread(g)` and monomial unit rigidity `spread(f*g) = 0 <-> (M1 = m1 /\ M2 = m2)`.
2. **Exact `Q[t, t^{-1}]` Bi-Ordered Support & `Q[F_2]` Non-Cyclic Commutation Audit (Python `0/0/0`):** Audits `36` Laurent product support/spread identities and `25` power-commutation identities for non-cyclic `u = a + b in Q[F_2]` (support sizes `[1, 2, 4, 8, 16]`).
