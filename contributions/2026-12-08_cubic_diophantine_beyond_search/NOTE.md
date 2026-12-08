# arXiv:2612.06358 — Cubic Diophantine Equations: Integer Solutions Beyond Direct Search

- **Author:** Bogdan Grechuk
- **arXiv:** `2612.06358`
- **Contribution ID:** `2026-12-08_cubic_diophantine_beyond_search`

## Formalized Results
Exact arbitrary-precision integer verification and 20 constructive `Init`-only zero-axiom Lean 4.36.0 theorems covering:
1. Pell continued fraction exactness for $d = 109$: convergent $(158070671986249)^2 - 109 \cdot (15140424455100)^2 = 1$ (`ex:Pell114`), plus exact evaluation of $2x^2 + y^2 + 15xyz + 1 = 0$ at $(-4743392230761615119582962, 211026059533155686772201, 3)$ (`ex:Pell3var`).
2. Shatrov–Grechuk 4-step Diophantine recursion (`eq:trans2`, `eq:trans4`, Vieta jumpings): algebraic divisibility & modular proofs that every step sends integer solutions of $x^3+x^2+y^2+xyz+1=0$ via $x^3+x+y^2+xyz+1=0$ back to integer solutions of $x^3+x^2+y^2+xyz+1=0$, generating multi-hundred-digit chains cleanly without search.
3. Explicit verification of the huge integer solution (`ex:x3px2py2p9xyzp1`) for $x^3 + x^2 + y^2 + 9xyz + 1 = 0$:
   - $(x, y, z) = (-19578556686240310295378317903565, -101658411567714319887, 418962851513108789978912616277180591709694)$
   obtained by applying the 4-step recursion to $(-3965, -43077, 354)$ and dividing $z$ by $9$.
