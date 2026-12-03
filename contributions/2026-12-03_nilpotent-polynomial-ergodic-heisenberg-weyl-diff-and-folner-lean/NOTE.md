# Norm Convergence of Generalized Polynomial Ergodic Averages: Constructive Lean 4 Heisenberg Step-2 Nilpotency, Weyl Finite-Difference Reduction & Folner Shift Telescoping

- **Original Paper:** Zhuowei Liu, [arXiv:2612.02228](https://arxiv.org/abs/2612.02228)
- **Date (UTC):** 2026-12-03T03:40:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`57290c605c30eb97`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_nilpotent_polynomial_ergodic.py`](src/verify_nilpotent_polynomial_ergodic.py), [`lean/NilpotentPolynomialErgodic.lean`](lean/NilpotentPolynomialErgodic.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhuowei Liu ([arXiv:2612.02228](https://arxiv.org/abs/2612.02228), *Norm convergence of generalized polynomial ergodic averages*) proves `L^2`-norm convergence (independent of Folner sequence) of multiple generalized polynomial ergodic averages for measure-preserving actions of finitely generated virtually nilpotent groups, characterizing convergence over virtually solvable groups iff virtually nilpotent.

## Our Verified Contribution

1. **Heisenberg `H_3(Z)` Step-2 Nilpotency, Weyl Finite-Difference Reduction & Folner Telescoping Defect (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively: (a) exact associativity, commutator `[g_1, g_2] = (0, 0, x_1 y_2 - x_2 y_1)`, and **step-2 nilpotency `[[g_1, g_2], g_3] = (0, 0, 0)`** of the discrete Heisenberg group `H_3(Z)`; (b) exact Weyl-Leibman 2nd finite-difference reduction `Delta_{h2} Delta_{h1} (a n^2 + b n + c) = 2 a h_1 h_2` (independent of `n`!); and (c) exact Folner interval shift telescoping `S(f, 1, N) - S(f, 0, N) = f(N) - f(0)` and parallelogram energy bound `(f(N) - f(0))^2 <= 2 f(N)^2 + 2 f(0)^2`.
2. **574-Check Heisenberg, Cubic Weyl-Difference & Cyclic-Shift Folner Audit (Python `0/0/0`):** Audits `343` `H_3(Z)` triples, `216` quadratic/cubic Weyl finite differences (`6 a h_1 h_2 h_3`), and `15` cyclic-shift Folner `L^2` defect bounds `N^2 ||U A_N f - A_N f||_2^2 <= 4 ||f||_2^2`.
