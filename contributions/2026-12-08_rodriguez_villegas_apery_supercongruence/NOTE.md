# arXiv:2612.09118 — Explicit Rodriguez–Villegas Supercongruences via Deformations of Apéry Sequences

- **Author:** Yibing Chen
- **arXiv:** `2612.09118`
- **Contribution ID:** `2026-12-08_rodriguez_villegas_apery_supercongruence`

## Formalized Results
Exact zero-float rational/integer/$p$-adic verification and 20 constructive `Init`-only zero-axiom Lean 4.36.0 theorems covering:
1. Exact Apéry numbers $\alpha_n = \sum_{k=0}^n \binom{n}{k}^2 \binom{n+k}{k}^2$, truncated Apéry polynomial reflection $P_p(-1 - X) = P_p(X)$, $P_p(n) = \alpha_n$, and 3-term Apéry recurrence $(n+1)^3 \alpha_{n+1} - (2n+1)(17n^2+17n+5)\alpha_n + n^3 \alpha_{n-1} = 0$.
2. Exact modular parametrization power-series verification through $O(q^{14})$: Chan–Zudilin identity $\Ap(y)^2 y = Z^2 x$, $\theta_q \log y = (1 - 9x)Z = \frac{1}{2}(E_2(\tau) - 2E_2(2\tau) - 3E_2(3\tau) + 6E_2(6\tau))$, compositional inverse $Q(y) = y U(y)$, canonical coordinate $\theta \log Q(y) = \Ap(y)^{-1} \Delta(y)^{-1/2}$ ($\Delta(y) = 1 - 34y + y^2$), and exact operator factorization $\mathcal L = \Ap^{-2}\Delta^{-1/2} \circ (q \frac{d}{dq})^3 \circ \Ap^{-1}$ on deformed series $W_E(y) = \Ap(y)U(y)^E$.
3. Newman–Ligozat mod-24 & cusp-order positivity + Sturm bound $B_2(6) = 2$, $B_4(N)$ checks across weight-four newforms $f_2, f_3, f_4, f_6$.
4. Direct exact rational supercongruence verification `thm:LTYZ`: $H_p(1/d) \equiv a_p(f_d) \pmod{p^3}$ for all four Calabi–Yau diagonal parameters $d \in \{2, 3, 4, 6\}$ at primes $p \in \{5, 7, 11, 13\}$, plus Wolstenholme boundary residue $P_p(\varepsilon) \equiv 1 \pmod{p^3}$.
