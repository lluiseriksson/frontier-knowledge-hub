# Positive Gradings of Local Algebras and Solvability of New Yau Algebras: Zero-Axiom [] Lean 4 Derivation Lie-Bracket Closure, Positive Grading Additivity & ADE Milnor-Orlik

- **Original Paper:** Zhiwen Liu, Stephen S.-T. Yau & Hao Zuo, [arXiv:2612.03016](https://arxiv.org/abs/2612.03016)
- **Date (UTC):** 2026-12-03T04:38:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`14cfae0cb6f50d74`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_positive_gradings_yau_algebras.py`](src/verify_positive_gradings_yau_algebras.py), [`lean/PositiveGradingsYauAlgebras.lean`](lean/PositiveGradingsYauAlgebras.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhiwen Liu, Stephen S.-T. Yau, and Hao Zuo ([arXiv:2612.03016](https://arxiv.org/abs/2612.03016), *Positive gradings of local algebras and solvability of new Yau algebras*) characterize local commutative algebras admitting positive integer gradings with no negative derivations, prove solvability of new moduli derivation Lie algebras outside stable type `D_4`, and compute semisimple quotients `sl_r(C)` on socle extensions `A(f) x| C^r`.

## Our Verified Contribution

1. **Zero-Axiom `[]` Universal Derivation Lie-Bracket Closure, Positive Grading Weight Additivity & ADE Milnor-Orlik (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) **ZERO-AXIOM `[]`** universal Leibniz closure of the Lie bracket `[D1, D2] = D1 o D2 - D2 o D1` of ANY two derivations in an abstract commutative algebra; (b) positive-grading weight additivity `wdeg(a + a', b + b') = wdeg(a, b) + wdeg(a', b')` and strict positivity `wdeg >= 1` on every non-constant monomial; and (c) **ZERO-AXIOM `[]`** exact cleared Milnor-Orlik identities `(d - w1)*(d - w2) = mu*w1*w2` across `A_2, A_3, D_4, D_5, E_6, E_7, E_8` plus `dim(sl_r) = r^2 - 1` (`r = 2, 3, 4`).
2. **Exact `sl_2` Local-Algebra Derivation & ADE Milnor-Orlik Audit (Python `0/0/0`):** Verifies `9` ADE Milnor-Orlik identities, `108` Leibniz checks and exact `[H, E] = 2E, [H, F] = -2F, [E, F] = H` commutation on all 6 basis monomials of `Q[x, y]/(x, y)^3`, and `sl_r` dimensions through `r = 15`.
