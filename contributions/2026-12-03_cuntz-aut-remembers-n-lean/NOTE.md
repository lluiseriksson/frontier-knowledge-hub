# Abstract Automorphism Group of Cuntz Algebra O_n Remembers n: Constructive Lean 4 Zero-Axiom [] Universal Group-Invariant Index Reconstruction, Distinct-n Non-Isomorphism & K_0(O_n) = Z/(n-1)Z Order Injectivity

- **Original Paper:** Valeriano Aiello, [arXiv:2612.00200](https://arxiv.org/abs/2612.00200)
- **Date (UTC):** 2026-12-03T15:43:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`73014371b5f032c3`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_cuntz_aut_remembers_n.py`](src/verify_cuntz_aut_remembers_n.py), [`lean/CuntzAutRemembersN.lean`](lean/CuntzAutRemembersN.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Valeriano Aiello ([arXiv:2612.00200](https://arxiv.org/abs/2612.00200), *The abstract automorphism group of the Cuntz algebra O_n remembers n*) proves that an abstract group isomorphism Aut(O_n) ~= Aut(O_m) implies n = m for all 2 <= n, m <= infinity.

## Our Verified Contribution

1. **Zero-Axiom `[]` Universal Group-Invariant Index Reconstruction (`GrpIso (Aut n) (Aut m) -> n = m`), Zero-Axiom `[]` Distinct-`n` Non-Isomorphism & Universal `K_0(O_n)` Order Injectivity (`n - 1 = m - 1 -> n = m` for `n, m >= 2`) (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** formalizes reconstruction logic and `K_0`-order injectivity.
2. **Exact-Q `n = 2..19` `K_0(O_n)` Order Separation Audit (Python `0/0/0`):** checks `18/18` distinct finite orders.
