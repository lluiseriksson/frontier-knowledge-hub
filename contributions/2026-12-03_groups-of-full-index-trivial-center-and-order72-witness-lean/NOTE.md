# Groups of Full Index Revisited: Constructive Lean 4 Trivial-Center Necessity, Class-LCM Divisibility & Zero-Axiom [] Order-72 Centerless Non-Full-Index Witness

- **Original Paper:** Alan R. Camina, Rachel D. Camina, Mark L. Lewis, Iris Gilabert & Jack Saunders, [arXiv:2612.02896](https://arxiv.org/abs/2612.02896)
- **Date (UTC):** 2026-12-03T04:38:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9f3da5121efeea8e`), Lean 4.36.0 `3/3` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_full_index_groups.py`](src/verify_full_index_groups.py), [`lean/FullIndexGroups.lean`](lean/FullIndexGroups.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alan R. Camina, Rachel D. Camina, Mark L. Lewis, Iris Gilabert, and Jack Saunders ([arXiv:2612.02896](https://arxiv.org/abs/2612.02896), *Groups of full index revisited*) investigate finite groups whose order equals the LCM of their conjugacy class sizes, exhibiting a centerless extension of an extraspecial `p`-group that fails to be of full index and analyzing almost simple groups.

## Our Verified Contribution

1. **Trivial-Center Necessity, Universal Class-LCM Divisibility & Zero-Axiom `[]` Order-72 Centerless Counterexample (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) **fundamental trivial-center necessity**: since every conjugacy class size divides `q = |G / Z(G)|`, `L = lcm(|cl(g)|) | q` forces `L <= q`, so `L = |Z(G)| * q` implies `|Z(G)| = 1`; (b) universal inductive list-LCM divisibility `(orall c in cs, c | M) -> listLcm cs | M`; and (c) **ZERO-AXIOM `[]`** exact class-equation & LCM classification of `S_3, A_4, S_4, A_5, S_5` (all full index), `D_8, D_{12}` (`|Z| = 2`, non-full-index), AND the explicit **centerless non-full-index group `F_3^2 x| D_8`** of order `72` (class sizes `[1, 4, 4, 6, 6, 9, 12, 12, 18]`, `lcm = 36 < 72`)!
2. **Exact Group-Table Conjugacy-Class Audit (`S_3..A_5`, `D_8`, `D_{12}`, `F_3^2 x| D_8`) (Python `0/0/0`):** Directly computes conjugacy classes, centers, and LCMs from explicit permutation/matrix multiplication, verifying `|Z(F_3^2 x| D_8)| = 1` with `lcm = 36 < 72`, plus `50` center-obstruction checks.
