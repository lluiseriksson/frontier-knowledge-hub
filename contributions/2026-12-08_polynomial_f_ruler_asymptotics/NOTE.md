# Notes on arXiv:2612.08564 — Asymptotics for Polynomial Generalizations of Golomb Rulers ($f$-Rulers)

- **arXiv ID:** `2612.08564`
- **Title:** *Asymptotics for polynomial generalizations of Golomb rulers*
- **Authors:** Wouter van Doorn, Aditya Gupta
- **Domain:** Additive Combinatorics / Sidon Sets ($f$-Rulers) (`math.CO`, `math.NT`)

## Core Mathematical Structure Verified

1. **Optimal Polynomial $f$-Ruler Asymptotic Constant (`thm:main`):**
   An $f$-ruler is a finite integer set in which every difference $d \ge 1$ occurs at most $f(d)$ times. Whenever $f(d) \sim L d^a$ with $a \ge 1$ and $L > 0$, the minimum diameter $D_f(n)$ of an $n$-mark $f$-ruler obeys:
   $$D_f(n) = \left(\frac{(a+1)^{\frac{a+2}{a+1}}}{(a+2) L^{\frac{1}{a+1}}} + o(1)\right) n^{\frac{a+2}{a+1}}.$$
   For LM rulers ($f(d) = d - 1 \implies a = L = 1$), this settles the sharp constant $\frac{2\sqrt{2}}{3} n^{3/2}$.

2. **Lower-Bound Polynomial Summations & Telescoping Triple/Single Weights (`sec:lower`, `rtriple`, `eq:totalweight`):**
   Consecutive ruler gaps bound $n - 1 \le \sum_{d=1}^k f(d)$ and $D_f(n) \ge \sum_{d=1}^k d f(d)$ (exact closed sums $\frac{k(k-1)}{2}$ and $\frac{k(k^2-1)}{3}$ for LM rulers). In the randomized upper-bound multiset $\mathcal{G}$ on $I = (h, 2h - \sqrt{h})$, triple gap blocks $(r, 2h-s, r)$ telescope exactly:
   $$\sum_{s=h+1}^{r-1}\big((r-s)^a - (r-s-1)^a\big) = (r - h - 1)^a,$$
   single-gap weights satisfy $r^a - 2(r-h)^a > 0$ identically for $r < 2h$ and integer $a \ge 1$ (since $2(r-h) < r \implies 2(r-h)^a \le 2^a(r-h)^a < r^a$), and combined total weight $W$ versus expected gap count balance via $1 + (2^{a+1} - 3) = 2^{a+1} - 2$ and $3 \cdot 1 + (2^{a+1} - 3) = 2^{a+1}$.

## Verification Artifacts

- **Zero-float exact-Q verifier:** `verify_polynomial_f_ruler_asymptotics.py` (`python -W error`, pure `fractions.Fraction`, `CERT_SHA256` certified).
- **Zero-import Lean 4.36.0 library:** `lean/PolynomialFRulerAsymptotics.lean` (`20` constructive `Init`-only theorems in `namespace PolynomialFRulerAsymptotics`, `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).
