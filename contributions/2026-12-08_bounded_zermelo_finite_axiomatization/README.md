# Foundation-Free Finite Axiomatization of Bounded Zermelo Set Theory (arXiv:2612.08080)

- **Source:** arXiv:2612.08080 (*A Foundation-Free Finite Axiomatization of Bounded Zermelo Set Theory*)
- **Python verifier:** [verify_bounded_zermelo_finite_axiomatization.py](verify_bounded_zermelo_finite_axiomatization.py) (pure stdlib, zero floats)
- **Lean 4.36.0 module:** [BoundedZermeloFiniteAxiomatization.lean](lean/BoundedZermeloFiniteAxiomatization.lean) (20 Init-only theorems, `ALL_ZERO_BAD` axioms)

## Mathematical Summary

1. Establishes without Foundation, Infinity, Replacement, or Choice that Bounded Zermelo ($\mathrm{BZ}_0$: Extensionality, Power Set, Empty, Pairing, Union, parameterized $\Delta_0$-Separation) is finitely axiomatizable via 9 existence principles $\mathbf{T}_9$ or an 8-axiom presentation using `A \ B`, `Q o R`, `Int(X)`, and `Mem(X)`.
2. Verifies derived pairing `{a,b} = C \ ((C \ {a}) \ {b})`, unordered Cartesian product $F_D(X) \cap F_D(Y)$, typed image extraction, Quine self-membership models, and doubleton non-universal obstruction (`lem:no-univ`).
3. Formalizes the unordered-pair endpoint lemma (`lem:endpoints`), disjoint-midpoint composition uniqueness, non-pair cardinality threshold ($\ge 3$), and finite-depth external supply (`lem:infinite`).
