# Largest Element Orders Do Not Characterize Finite Simple Groups (`arXiv:2611.37698`)

- **Paper:** Jinbao Li, Wujie Shi, and Yong Yang, *Largest Element Orders Do Not Characterize Finite Simple Groups* (`arXiv:2611.37698`).
- **Core Group-Theoretic & Number-Theoretic Results:**
  1. **Arbitrarily Long Initial Spectrum Agreement for Simple Groups (`thm:main`, `cor:q9`):**
     For every odd prime $p$ and integer $k \ge 1$ ($q = p^{2^k}$), $S = \mathrm{PSp}_6(q)$ and $G = \Omega_7(q)$ are non-isomorphic simple groups of equal order
     $$|S| = |G| = \frac{q^9}{2}(q^2-1)(q^4-1)(q^6-1)$$
     and identical $p'$-spectrum $\omega_{p'}(S) = \omega_{p'}(G)$, sharing the **$k$ largest element orders** $N, N/2, \dots, N/2^{k-1}$ for $N = \frac{(q-1)(q^2+1)}{2} > p(q^2+1)$ (strictly above max $p$-divisible orders $p(q^2+1)$ in $S$ and $\frac{p(q^2+1)}{2}$ in $G$). At $q = 9$ ($p=3, k=1$, actually $k+3=4$ matches), both groups share `(410, 365, 364, 328)` before splitting at $m_5(\mathrm{PSp}_6(9)) = 246 > 205 = m_5(\Omega_7(9))$.
  2. **General Alternating-vs-Product Obstruction (`thm:main+`, `lem:bounds`):**
     For $S = A_{324}$ and $G = A_{323} \times C_2^2 \times C_3^4$, $|S| = |G|$ (since $4 \cdot 81 = 324$) and both share the top three element orders $m_1 = 410 D, m_2 = 246 D, m_3 = 235 D$ ($D = 3\,829\,100\,877\,561\,960$), ruled by exact extremal prime-power inequalities ($B_1, B_2, B_3$, $41^{47}\cdot 47^{38} < 940^{47}$, $8\cdot 82^4 < 141^4$).
- **Artifacts:**
  - Exact integer spectrum & Landau-function verifier: `verify_simple_groups_largest_element_orders.py`
  - Zero-axiom Lean 4 formalization: `SimpleGroupsLargestElementOrders.lean`
