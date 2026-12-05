# arXiv:2611.38704 — Clusters of Farey fractions with polynomial denominators and the large sieve

- **Authors:** Stephan Baier, Chandler C. Corrigan, Sean B. Lynch, Liangyi Zhao
- **arXiv:** `2611.38704` (`math.NT`, 28 Nov 2026)
- **Role in Hub:** Disproves Halupczok–Munsch's polynomial large-sieve conjecture for every polynomial $f \notin \mathcal{E}_k$ via ramification and leading-monomial Farey fraction clusters, matches upper/lower bounds for non-degenerate quadratics, and achieves the first unconditional improvement over Baier–Zhao (`2008`) for square moduli $q^2$ ($\frac{1}{2} \to \frac{2}{5}$ at $N = Q^3$).

## Exact Verified Highlights
1. **Ramification & Leading-Monomial Farey Clusters (`eq:cluster`, `lem:cong`, `ex:leading`):**
   - Verified universal algebraic identity $\frac{A^2}{(gA)^2+1} = \frac{1}{g^2} - \frac{1}{g^2((gA)^2+1)}$ and checked reduced clusters at $Q=100, g=10$ and cubic flat class $f(1+2u) = 8u^3 + 5 \equiv 5 \pmod 8$ clustering near $5/8$.
   - Checked Example `ex:leading` reduced clusters for $f_5 = X^5+X+1$ ($L=3, Q=243, b=36, t=4..6$) and $f_4 = X^4+X+1$ ($L=8, Q=4096, b=2048, t=2$) within $1/(32N)$ and $1/(16N)$ of $1/b^k$.
2. **Square-Moduli Crossover & Exponent Gaps (`Theorem main:squares`, `sec:lit`):**
   - Verified Theorem `main:squares` ($Q^{8/5}N^{3/5}$) strictly beats Baier–Zhao across $N = Q^\nu$ iff $\nu \in (11/4, 4)$, cutting the critical excess from $1/2$ to $2/5$, and proved Halupczok's $\omega = ((k-1)(k-2)+2)^{-1} \le 1/k$ for all $k \in \mathbb{N}$.
3. **Modular Square Roots & Two-Way Counting Congruence (`lem:sqrtZ`, `lem:roots`, `eq:introeq`):**
   - Exhaustively verified `lem:sqrtZ` divisor class bound $2^{\omega(s)+1}$ across **1,176** pairs $(s, h)$ ($1 \le s \le 48$) in Python and ($1 \le s \le 20$) in Lean.
   - Proved universally in `Int` that $u a - v q^2 = t^2$ with $q \bar q = 1 + k u$ implies $(t \bar q)^2 + v \equiv 0 \pmod u$.

## Artifacts
- `verify_farey_poly_clusters.py` — Pure-stdlib zero-float Diophantine & cluster verifier (`OVERALL: ALL PASS`, `CERT_SHA256=77021ff5b6e9ad4abf9d10101f1375f824206cbe96d329ba485aeddf4eb08345`).
- `FareyPolyClusters.lean` — 20 constructive zero-axiom Lean 4.36.0 theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`).
