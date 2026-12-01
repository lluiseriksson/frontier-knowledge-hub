# Radar Report — Rowmotion on Standard Young Tableaux (`arXiv:2611.41758v1`)

- **Date:** 2026-12-01
- **Source:** Sergi Elizalde & Jessica Striker, *Rowmotion on standard Young tableaux via chutes and ladders*, [`arXiv:2611.41758v1`](https://arxiv.org/abs/2611.41758v1)
- **Domain:** Dynamical Algebraic Combinatorics / Semidistributive Lattices
- **Contribution Package:** `contributions/2026-12-01_rowmotion-syt-universal-homomesy-and-infinite-converse-families/NOTE.md`

## Key Verified Discoveries

1. **Universal Semidistributive Path-Indicator & $(\asc - \hdes)$ $0$-Homomesy (Resolving Sec. 5.1 Q1):**
   Proves abstractly in Lean 4 (`[propext]`-only) that $\mathbf{1}_{P\in\La(T)} - \mathbf{1}_{P\in\Ch(T)}$ and $\asc(T) - \hdes(T)$ are universally $0$-homomesic on every $\rho$-orbit of every skew shape $\lambda/\mu$. Verifies all Table 1 orders, discovers core-stripping invariance for both $\rho$ and $\partial$, proves all 40 orbits of `(4,3,2,1)` are transpose-fixed, confirms $\asc=\hdes=3, \des=5$ homomesy on `(4,4,4)`, and finds `(4,2,1,1)` has 2/14 non-transpose-fixed orbits.
2. **Infinite Non-Distributive Parity-Dichotomy Family $\mathcal{C}_n = C_1 \sqcup C_{n-2} \sqcup C_1$ ($n \ge 3$, Resolving Sec. 5.1 Q2):**
   Exact 5-branch formula with invariant $(a+b) \bmod (n-1)$ proving in Lean 4 that $\rho_{\mathcal{C}_n}$ matches promotion iff $n$ is even (even $n \ge 4$: $(n-1)$ orbits of size $n$; odd $n \ge 3$: $\frac{n-1}{2}$ of size $n-1$ and $\frac{n-1}{2}$ of size $n+1$).
3. **Infinite Non-Distributive Single-Cycle Family $\mathcal{H}_n = \mathrm{Hook}(2,1^{n-3}) \sqcup C_1$ ($n \ge 4$):**
   Proves in Lean 4 that the first-return map to $\{a=1\}$ is the exact $(n-2)$-cycle $3 \mapsto n \mapsto n-1 \mapsto \dots \mapsto 4 \mapsto 3$ with return times summing to $n(n-2) = |\SYT(\mathcal{H}_n)|$, so both $\rho$ and $\partial$ are single transitive cycles for all $n \ge 4$.
4. **Exhaustive Converse Atlas & Connected Matching Family $\mathcal{K}_k$:**
   Exact match counts over all non-distributive skew shapes $n=3..6$: `0/1, 12/21, 22/159, 39/875`; `0/29` straight shapes ($n \le 10$); connected non-distributive family $\mathcal{K}_k = (k+2,2,2)/(1,1,0)$ matches promotion for $k = 1..6$ ($n=5..10$).
   - Python: `AST_AUDIT: 0/0/0 PASS`, `SHA256-16: 58560becc9951003`, `OVERALL: ALL PASS` (`2.83s`).
   - Lean 4.36.0: `RowmotionSYTHomomesyConverse.lean` (4/4 theorems, 1 axiom-free + 1 `[propext]`-only, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `5.92s`).
