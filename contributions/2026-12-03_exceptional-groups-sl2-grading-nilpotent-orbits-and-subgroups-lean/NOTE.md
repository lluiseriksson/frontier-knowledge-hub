# Nilpotent Orbits in Maximal Subgroups of Exceptional Groups: Constructive Lean 4 sl_2-Grading Orbit Dimension & Evenness + Zero-Axiom G_2..E_8 & Maximal-Subgroup Cert

- **Original Paper:** Adam R. Thomas, [arXiv:2612.02156](https://arxiv.org/abs/2612.02156)
- **Date (UTC):** 2026-12-03T01:47:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2c1b405c92e7fd83`), Lean 4.36.0 `2/2` (`0 Classical.choice`, `1` axiom-free)
- **Files:** [`src/verify_exceptional_nilpotent_orbits.py`](src/verify_exceptional_nilpotent_orbits.py), [`lean/ExceptionalNilpotentOrbits.lean`](lean/ExceptionalNilpotentOrbits.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Adam R. Thomas ([arXiv:2612.02156](https://arxiv.org/abs/2612.02156), *Nilpotent orbits in the Lie algebras of maximal subgroups of exceptional algebraic groups*) classifies the containing nilpotent orbit in `G` for every nonzero nilpotent orbit of every reductive maximal connected subgroup `M < G` across all 5 exceptional types `G_2, F_4, E_6, E_7, E_8` (`thm:main`, `tab:E8-A2E6`).

## Our Verified Contribution

1. **Universal `sl_2`-Grading Orbit-Dimension/Evenness & Zero-Axiom Exceptional-Type Cert (Lean 4):** Proves constructively (`0 Classical.choice`): (a) for EVERY symmetric `sl_2`-grading `(d_0, d_1, tail)`, `dim O_e = dim g - (d_0 + d_1) = d_1 + 2 * sum tail`, which is ALWAYS even whenever `d_1 = 2k` (symplectic `g_1`); AND (b) with **ZERO axioms (`[]`)** certifies all 5 exceptional Lie algebras (`G_2:14, F_4:52, E_6:78, E_7:133, E_8:248`), exact minimal nilpotent orbit dimensions `2 h^vee - 2` (`6, 16, 22, 34, 58`), AND maximal equal-rank reductive subgroup embeddings (`A_2 < G_2`, `A_2+A_2 < F_4`, `B_4 < F_4`, `A_1+A_5 < E_6`, `A_7 < E_7`, `A_2+E_6 < E_8`, `D_8 < E_8`, `A_1+E_7 < E_8`)!
2. **5-Exceptional-Type, 14-Maximal-Subgroup & 48-Grading Audit (Python `0/0/0`):** Verifies all 5 exceptional root systems, 14 Borel–de Siebenthal equal-rank maximal subgroups, and 48 synthetic `sl_2`-gradings.
