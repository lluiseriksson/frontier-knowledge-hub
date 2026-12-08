# arXiv:2612.09208 — Lower Bound for Primes of Isogenous Reduction of Elliptic Curves

- **Authors:** Chantal David, Yu Fu, Tian Wang
- **arXiv:** `2612.09208`
- **Contribution ID:** `2026-12-08_isogenous_reduction_elliptic_lower`

## Formalized Results
Exact zero-float integer/rational arithmetic verification and 20 constructive `Init`-only zero-axiom Lean 4.36.0 theorems covering:
1. Quantitative Charles–Autissier lower bound $|\mathcal S_{E, E'}(x)| \gg (\log \log x)^\eta$ ($0 < \eta < 1/2$) via arithmetic intersection number sum $\sum_{v \in \Sigma_K} I_v(N) + G_\infty(N) = 6 d_K e_N \log N + O(e_N \log\log N)$ (`autissier`).
2. Dedekind Hecke-translate degree function $e_N = N \prod_{p \mid N}(1 + 1/p)$ verified over exact integers for $N = 1..30$ including multiplicativity and prime-power values $e_{p^k} = p^{k-1}(p+1)$.
3. Néron–Severi & Kummer surface Picard rank jump (`Sec. 1`): $\rho(E \times E') = 2 + \operatorname{rank}_{\mathbb Z} \operatorname{Hom}(E, E')$ and Shioda's Kummer identity $\rho(\operatorname{Kum}(A)) = 16 + \rho(A) = 18$ generically vs $> 18$ across all primes $v \in \mathcal S_{E, E'}$.
4. Explicit $\mathbb F_p$ point-counting & Frobenius trace $a_p$ computation across primes $5 \le p \le 97$ comparing CM curve $E: y^2 = x^3 - x$ ($a_p = 0$ for $p \equiv 3 \pmod 4$) against non-CM curve $E': y^2 = x^3 + x + 1$, verifying Hasse bound $a_p^2 \le 4p$ and isolating explicit primes of geometrically isogenous reduction ($a_p(E) = \pm a_p(E')$ or joint supersingular reduction).
