# Cycle #552 MEGA-MILESTONE (10,000 theorems) — On the Density of Repeated Entries in Pascal's Triangle

- **arXiv:** [`2611.34736`](https://arxiv.org/abs/2611.34736) ([math.NT])
- **Authors:** Amir Leshem, Eitan Sayag (Bar-Ilan University / Ben-Gurion University)
- **Domain:** Analytic & Combinatorial Number Theory / Binomial Coefficients / Singmaster's Conjecture
- **Slug:** `pascal_triangle_repeated_density`

## Paper Summary & Audit Notes

Leshem & Sayag analyze the distributional behavior of integers $a > 1$ appearing $N(a) > 2H$ times in Pascal's triangle ($\mathcal{E}_H = \{a \ge 3 : N(a) > 2H\}$, counting function $A_H(x) = \#(\mathcal{E}_H \cap [1, x])$ and Dirichlet series $\mathcal{D}_H(s) = \sum_{a \in \mathcal{E}_H} a^{-s}$):

1. **Multiplicity Bounds & Diagonal Trichotomy (`Sec. 2`, `Lem. 1–2`):**
   - Separating edge occurrences $\binom{a}{1} = \binom{a}{a-1} = a$ from nontrivial left-half occurrences $M(a) = \#\{(n, k) : 2 \le k \le n/2,\ \binom{n}{k} = a\}$ gives sharp bounds $2 + M(a) \le N(a) \le 2 + 2M(a)$, and $a \in \mathcal{E}_2 \iff M(a) \ge 2$ (`Lem. 4`).
   - Elementary lower bounds $\binom{n}{k} \ge (n/k)^k$ ($1 \le k \le n$) and $\binom{n}{k} \ge \binom{2k}{k} \ge 2^k$ ($n \ge 2k$) yield uniform tail bound $A_H(x) \le P_{H+1}(x) \ll_H x^{1/(H+1)}$.
2. **Sharp Dichotomy $\lambda(\mathcal{E}_1) = 1/2$ vs $\lambda(\mathcal{E}_H) = 0$ ($H \ge 2$) (`Thm. 1–3`):**
   - For $H \ge 2$: Bombieri–Pila + absolute irreducibility of $F_{r,s}(U,V) = s!(U)_r - r!(V)_s$ (since $(r,s) = (2,4) \implies 2!/4! = 1/12 \ne 1/4$) gives $A_H(x) \ll_{H,\varepsilon} x^{1/(H(H+1)) + \varepsilon}$, and Rémond's genus-$\ge 2$ explicit height bound yields $A_2(x) \le \exp(2 \log x / (\log\log x)^{1/4}) \ll_\varepsilon x^\varepsilon$, making $\mathcal{D}_H(s)$ holomorphic on all $\Re s > 0$.
   - For $H = 1$: Each $k$-th nontrivial diagonal supplies $(k! x)^{1/k}$ with multi-diagonal intersection overcount $\Delta_K(x) \le (K - 2) A_2(x)$, yielding asymptotic expansion $A_1(x) = \sum_{k=2}^K (k! x)^{1/k} + O_K(x^{1/(K+1)})$ and meromorphic continuation of $\mathcal{D}_1(s)$ to $\Re s > 0$ with simple real poles precisely at $s = 1/k$ ($k \ge 2$) of residue $(k!)^{1/k}/k$.
   - **Small arithmetic check (`Lem. 5`, l. 488):** Confirmed `2!/5! = 1/60`, `2!/6! = 1/360`, `2!/8! = 1/20160`, `3!/4! = 1/4`. Note `Beukers–Shorey–Tijdeman Thm. 2.2` permits genus $\le 1$ at `(3,4)` only for special $\lambda \ne 1/4$ (specifically $\lambda = -1$ or finite list excluding $+1/4$), confirming why `Lem. 5` holds cleanly.
3. **Lind–Singmaster Fibonacci Family & Double-Exponential Sparsity (`App. 1`):**
   - Exact binomial collision identity $\binom{F_{2i+2} F_{2i+3}}{F_{2i} F_{2i+3}} = \binom{F_{2i+2} F_{2i+3} - 1}{F_{2i} F_{2i+3} + 1}$ (`b_1 = 3003`, multiplicity $8$ via additional $\binom{78}{2}$!), proved constructively from Cassini's identity $F_{2i+1} F_{2i+3} - F_{2i+2}^2 = 1$, growing doubly exponentially ($\log\log b_i \sim 4i \log \varphi$, counting law $\#(\mathcal{F} \cap [1,x]) = \frac{\log\log x}{4 \log \varphi} + O(1)$).

## Verification Artifacts

- [`PascalTriangleRepeatedDensity.lean`](PascalTriangleRepeatedDensity.lean): 20 constructive theorems in Lean 4.36.0 (`-DwarningAsError=true`, `#print axioms` audited: `0 sorry`, `0 Classical.choice`, `0 Quot.sound`) formalizing binomial identities, $3003$ multiplicity-8 witness, Fibonacci Cassini identity $F_{2n+1} F_{2n+3} = F_{2n+2}^2 + 1$, exact criterion $N(K+1) = (N-K)(N-K-1) \implies \binom{N}{K} = \binom{N-1}{K+1}$ proving Lind–Singmaster universally for all $i \ge 1$, central bound $\binom{2k}{k} \ge 2^k$, and multiplicity inequalities.
- [`verify_pascal_triangle_repeated_density.py`](verify_pascal_triangle_repeated_density.py): Pure-stdlib exact `int`/`Fraction` verifier (`python3 -W error`, zero floats) testing exact $N(a), M(a)$ over $a \le 10^5$, verifying $\mathcal{E}_1, \mathcal{E}_2$ containment & $2+M \le N \le 2+2M$, Lind–Singmaster $b_1..b_4$ huge exact binomial collisions, Avanesov `(2,3)` values `{120, 1540, 7140}` (`C(16,2)=C(10,3)=120`, `C(56,2)=C(22,3)=1540`, `C(120,2)=C(36,3)=7140`), de Weger `(2,4)` unique `210 = C(21,2) = C(10,4)`, `BST` $\lambda = r!/s!$ checks, and $\binom{n}{k} \ge (n/k)^k$.
