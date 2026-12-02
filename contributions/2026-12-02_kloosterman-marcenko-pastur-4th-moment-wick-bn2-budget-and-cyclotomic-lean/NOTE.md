# High-Dimensional Sample Covariance Matrices from Kloosterman Sums (`arXiv:2612.01584`): Disjoint-Interval 4th-Moment Wick+Kurtosis Identity, `B_N^2` Cauchy–Schwarz Budget & Exact Cyclotomic Kloosterman Moments

- **Original Paper:** Dandan Jiang, Shuhang Liu & Ping Xi, *"High-Dimensional Sample Covariance Matrices from Kloosterman Sums: A Marčenko–Pastur Limit"*, [arXiv:2612.01584](https://arxiv.org/abs/2612.01584) (2026).
- **Attribution & Scope:** The shifted Kloosterman correlation lemma (`lem:smooth_shifted_correlation`), quantitative second- and fourth-order mixed moment bounds (`lem:low_order_moments`), quadratic-form concentration (`prop:quadratic_form`), and Marčenko–Pastur limit under $B_N^2 = o(N\sqrt{p_1})$ (`thm:MP`) are due to Jiang, Liu & Xi (`arXiv:2612.01584`). Our contribution is a constructive, zero-`Classical.choice` Lean 4.36.0 formalization of the diagonal 4th-moment Wick + excess-kurtosis partition identity, the discrete Cauchy–Schwarz inequality driving the $B_N^2$ arithmetic error budget, the Chebyshev-$U$ recurrence, and a zero-axiom Sato–Tate orthonormality certificate, paired with a first-principles zero-float cyclotomic $\mathbb{Z}[\zeta_p]$ audit of Kloosterman power moments (Kloosterman 1926 / Salié identity) and a `256`-quadruple disjoint-interval audit.

## Verified Results

1. **Diagonal 4th-Moment Wick + Excess-Kurtosis Identity (`lem:low_order_moments` — `fourth_moment_diagonal_wick_kurtosis_identity`):**
   Proves identically over `Int`:
   $$3 H(H-1)\sigma^4 + H \kappa_4 = 3 H^2 \sigma^4 + H(\kappa_4 - 3\sigma^4),$$
   yielding `eq:fourth-moment-polynomial-refined` ($3 + \frac{1}{H}(\kappa_4/\sigma^4 - 3)$) directly from the `(2,2)` and `(4)` shift-multiplicity decomposition. Verified across all `256` index quadruples of disjoint intervals of lengths `(3, 5, 2, 4)` in pure-`ℚ` Python.
2. **Discrete Cauchy–Schwarz & `B_N^2` Concentration Budget (`prop:quadratic_form` -> `thm:MP` — `cauchy_schwarz_list_int`):**
   Constructively proves $\bigl(\sum a_k b_k\bigr)^2 \le \bigl(\sum a_k^2\bigr)\bigl(\sum b_k^2\bigr)$ over arbitrary finite integer lists with `0 Classical.choice`, formalizing the $\bigl(\sum_{i,j} |A_{ij}|\sqrt{H_i H_j}\bigr)^2 \le \|A\|_F^2 B_N^2$ step that dictates the $B_N^2 = o(N\sqrt{p_1})$ regime of Theorem `thm:MP`.
3. **Chebyshev-$U$ Sato–Tate Orthonormality & Exact Excess Kurtosis `-1` (`chebyshev_u_recurrence_identities`, `sato_tate_chebyshev_ortho_and_salie_cert`):**
   - Proves `U_2(y/2) = y^2 - 1`, `U_3(y/2) = y^3 - 2y`, `U_4(y/2) = y^4 - 3y^2 + 1`.
   - Zero-axiom Lean kernel certificate (`does not depend on any axioms`) for the `5×5` Sato–Tate Gram matrix $\langle U_a, U_b \rangle_{\mathrm{ST}} = \delta_{ab}$ and exact excess kurtosis $C_2/C_1^2 - 3 = -1$ (extended to `9×9` in Python).
4. **First-Principles Cyclotomic $\mathbb{Z}[\zeta_p]$ Kloosterman Power Moments (`verify_kloosterman_mp_moments.py`):**
   Computes exact additive-character power sums over $\mathbb{Z}[\zeta_p]$ with ZERO floats for all primes $p \in \{5, 7, 11, 13, 17, 19\}$, certifying $\sum_{a=0}^{p-1} K_p(a) = 0$, $\sum_{a=0}^{p-1} K_p(a)^2 = p(p-1)$, and the exact Kloosterman–Salié 4th moment $\sum_{a=0}^{p-1} K_p(a)^4 = p(2 p^2 - 3 p - 3)$ (normalizing to $2 - 3/p - 3/p^2 \to C_2 = 2$), plus Marčenko–Pastur Narayana moments $m_1, \dots, m_5$.

## Reproducibility

- **Python (`0/0/0` AST audit):**
  ```bash
  python -W error src/verify_kloosterman_mp_moments.py
  ```
- **Lean 4.36.0 (`4/4` theorems, `0 Classical.choice`, `1` axiom-free, `0 warnings`):**
  ```bash
  lean -DwarningAsError=true lean/KloostermanMPMoments.lean
  ```
