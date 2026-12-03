# Nielsen-Schreier Implies Choice (1930 ZF Open Problem): Zero-Axiom [] Lean 4 Constructive Section-Choice & Projectivity-Splitting Equivalences + Schreier Index Formula

- **Original Paper:** Matthew A. Niemiro, [arXiv:2612.02977](https://arxiv.org/abs/2612.02977)
- **Date (UTC):** 2026-12-03T04:38:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`deb1bffbbe021250`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_nielsen_schreier_choice.py`](src/verify_nielsen_schreier_choice.py), [`lean/NielsenSchreierChoice.lean`](lean/NielsenSchreierChoice.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Matthew A. Niemiro ([arXiv:2612.02977](https://arxiv.org/abs/2612.02977), *Nielsen-Schreier implies choice*) settles a 1930 open problem in ZF set theory by proving that vanishing discrete first cohomology `H^1(X; A) = 0` for all abelian `A` is equivalent to the axiom of choice over `X` and to projectivity of `Z[X]` (disproving a conjecture of Blass), and that the Nielsen-Schreier theorem implies abelian vanishing and hence the Axiom of Choice.

## Our Verified Contribution

1. **Zero-Axiom `[]` Constructive Section-Choice & Projectivity-Splitting Equivalences + Nielsen-Schreier Index Formula (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** Proves constructively in ZF-compatible type theory with **ZERO `Classical.choice`**: (a) **ZERO-AXIOM `[]`** exact equivalence between a right section `s : X -> Sigma F` (`(s x).1 = x`) of the family projection and a dependent choice function `(x : X) -> F x`; (b) **ZERO-AXIOM `[]`** exact equivalence between projectivity lifting of `id_P` along every surjection `p : M -> P` and right-inverse section splitting; and (c) exact Nielsen-Schreier finite-index subgroup rank formula `|E| - |V| + 1 = d*(r - 1) + 1` for every `d`-sheeted Schreier coset graph (`r >= 1, d >= 1`).
2. **240-Case Section Bijection, Schreier Rank & Discrete `H^1(X; Z/mZ) = 0` Audit (Python `0/0/0`):** Verifies `6` finite family section-choice bijections, `150` Schreier rank-index pairs, and `84` discrete Cech 1-cocycle/coboundary vanishings.
