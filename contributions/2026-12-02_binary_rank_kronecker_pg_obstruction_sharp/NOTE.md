# Improved Covering Families ($t(27) \le 406 < 410$), Universal $\mathrm{PG}(m-1, 2)$ Mod-$2^{m-2}$ Lower-Bound Obstructions, Exact $f_3(2) = 8$, $f_4(2) = 9$, and Maximality of the $74$-Point $7^3$ Set (`arXiv:2612.00585`)

- **Target Paper:** Naoto Nishida, *"Computer-verified results on the binary rank of Kronecker powers and on point sets with no three collinear in the $7\times 7\times 7$ grid"*, `arXiv:2612.00585` (Nov/Dec 2026).
- **Target Results Improved & Limitations Addressed:**
  1. **Theorem 1 & Table 2 ($t(27) \le 410$):** Strictly improved on **two rows** ($N_3(27) \le 5$ vs `6`, $N_4(27) \le 8$ vs `9`), cutting $t(27)$ from **`410` to `406`** (doubling the margin below $\lfloor(5/4)^{27}\rfloor = 413$ from `3` to `7` and sharpening $\br(M^{\otimes 27})$ by $4^{27}\cdot 4 = 72{,}057{,}594{,}037{,}927{,}936$ rectangles!).
  2. **Section 7 Limitation (*"The search gives no lower bounds on $N_m(k)$"*):** Proved a general **$\mathrm{PG}(m-1, 2)$ hyperplane double-counting + mod-$2^{m-2}$ slack congruence obstruction**, yielding exact values $f_3(2) = 8$, $f_4(2) = 9$, universal $f_m(2) \le 2m + 1$ ($\forall m \ge 4 \implies N_m(2m+2) \ge 3$), exact Fano integral packing formula ($7q / 7q+1 / 7q+4$), and cascading lower bounds $N_3(5) \ge 2, N_3(9) \ge 3, N_3(19) \ge 4$.
  3. **Proposition 3 (Table 3 Census) & Proposition 4 ($74$-Point Set in $\{0,\dots,6\}^3$):** Independently audited all 11 matrices ($M, B, A, T_1\dots T_8$) and proved that Nishida's 74-point set is **inclusion-maximal** (all 269 remaining grid points are blocked by collinear pairs).
- **Verification Floor:**
  - Zero-float pure-stdlib exact verifier: [`src/verify_binary_rank_kronecker_pg_obstruction_sharp.py`](src/verify_binary_rank_kronecker_pg_obstruction_sharp.py) (`python -W error`, `OVERALL: ALL PASS`, SHA-256 `abe86de029ea5a44fe180053161c93197e46beffd4d11eb5bee78f3f8698f0b3`).
  - Zero-dependency Lean 4.36.0 formalization: [`lean/BinaryRankKroneckerPgObstructionSharp.lean`](lean/BinaryRankKroneckerPgObstructionSharp.lean) (`20/20` theorems, `LEAN_EXIT=0`, `4.45s`, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `7` axiom-free + `3` `[propext]`-only).

---

## 1. Strict Improvement of Nishida's Theorem 1: $N_3(27) \le 5$, $N_4(27) \le 8$, and $t(27) \le 406$

**Theorem 1.** *There exist explicit covering families of binary matrices over $\mathbb{F}_2$ proving:*
1. *$N_3(27) \le 5$ (improving Nishida's Table 2 entry `6` -> `5`, checked exhaustively over all $\binom{27}{3} = 2{,}925$ triples directly in both Python and the Lean 4.36.0 kernel!),*
2. *$N_4(27) \le 8$ (improving Nishida's Table 2 entry `9` -> `8`, checked exhaustively over all $\binom{27}{4} = 17{,}550$ quadruples!).*

*By Lemma 1 duality ($N_m(27) = N_{27-m}(27)$), this saves four matrices in total and sharpens Theorem 1 of `arXiv:2612.00585` to:*
$$t(27) \le 2(1 + 1 + 3 + \mathbf{5} + \mathbf{8} + 11 + 14 + 17 + 19 + 22 + 24 + 25 + 26 + 27) = \mathbf{406},$$
$$\br(M^{\otimes 27}) \le 4^{27}\cdot 406 = 7{,}313{,}845{,}794{,}849{,}685{,}504 < 7{,}385{,}903{,}388{,}887{,}613{,}440 = 4^{27}\cdot 410 < 5^{27},$$
*more than doubling the safety margin below $\lfloor (5/4)^{27} \rfloor = 413$ from $3$ to $7$.*

---

## 2. Universal $\mathrm{PG}(m-1, 2)$ Mod-$2^{m-2}$ Hyperplane Parity Obstruction & Exact $f_3(2) = 8, f_4(2) = 9$

Let $f_m(r) := \max\{k \ge 1 : N_m(k) \le r\}$ be the maximum number of columns coverable by $r$ matrices in $\mathbb{F}_2^{m \times k}$ (so $N_m(k) \ge r + 1 \iff k > f_m(r)$). For every $m \ge 2$, $f_m(1) = m + 1$ (any $m$ independent columns determine the unique $(m+1)$-st vector $\mathbf{1}$).

**Theorem 2 (Hyperplane Double-Counting & Mod-$2^{m-2}$ Slack Congruence).** *Let $m \ge 3$, $r \ge 1$, and $S \subseteq (\mathrm{PG}(m-1, 2))^{r+1}$ be any valid $(r+1)$-matrix covering code of size $W = |S|$. Partition $S$ by its last coordinate into multiplicities $(x_v)_{v \in \mathrm{PG}(m-1, 2)}$ with $\sum_v x_v = W$. For every hyperplane $H \subset \mathrm{PG}(m-1, 2)$, every $m$-subset of $\bigcup_{v \in H} S_v$ is linearly dependent in the last coordinate, so $\sum_{v \in H} x_v \le B := f_m(r)$. Setting $s_H := B - \sum_{v \in H} x_v \ge 0$ and $s_u := \sum_{H \ni u} s_H$:*
1. *(Hyperplane induction)* $(2^{m-1} - 1) W \le (2^m - 1) B$, so $f_m(r+1) \le \left\lfloor \frac{2^m - 1}{2^{m-1} - 1} f_m(r) \right\rfloor$ (which is exact at $m = 2$, recovering $f_2(r) = 3^r$ and $N_2(k) = \lceil \log_3 k \rceil$).
2. *(Exact mod-$2^{m-2}$ slack congruence)* Summing over all $2^{m-1} - 1$ hyperplanes through any point $u \in \mathrm{PG}(m-1, 2)$ yields
   $$2^{m-2} x_u + (2^{m-2} - 1) W = (2^{m-1} - 1) B - s_u \implies s_u \equiv W - B \pmod{2^{m-2}} \qquad \forall u \in \mathrm{PG}(m-1, 2).$$
3. *(Exact Fano Integral Packing Law, $m = 3$)* For every integer $B = 3q + \rho$ ($\rho \in \{0, 1, 2\}$):
   $$\max\left\{\sum_{v \in \mathrm{PG}(2,2)} x_v : x_v \in \mathbb{Z}_{\ge 0}, \, \sum_{v \in L} x_v \le B \; \forall L\right\} = \begin{cases} 7q & (\rho = 0), \\ 7q + 1 & (\rho = 1, \text{ strictly } 1 \text{ below } \lfloor 7B/3 \rfloor = 7q+2), \\ 7q + 4 & (\rho = 2). \end{cases}$$
   At $B = 4$ ($q = 1, \rho = 1$), $W = 9$ has $\sum_H s_H = 1$ while $W - B = 5 \equiv 1 \pmod 2$ forces $3\sum_H s_H \ge 7$, a contradiction! Combined with our explicit 8-column $3\times 8$ pair, this proves **$f_3(2) = 8$** (exact) and cascades to **$f_3(3) \le 18 \implies N_3(9) \ge 3, \, N_3(19) \ge 4$**.
4. *(Exact $f_4(2) = 9$ and Universal $f_m(2) \le 2m + 1$ for all $m \ge 4$)*
   - At $m = 4, B = 5, W = 10$: $\sum_H s_H = 5$ and $s_u \equiv 1 \pmod 4$ with $\sum_u s_u = 35$ forces $k_5 = 5$ points with $s_u = 5$, impossible since distinct hyperplanes in $\mathrm{PG}(3, 2)$ meet in $3 < 5$ points while a single hyperplane has $7 \neq 5$ points! Combined with our explicit 9-column $4\times 9$ pair, this proves **$f_4(2) = 9$** (exact).
   - For **every** $m \ge 5$, at $B = m + 1, W = 2m + 2$: $\sum_H s_H = m + 1$, while $0 < W - B = m + 1 < 2^{m-2}$ forces $s_u \ge m + 1$ at every point $u$, giving $(2^{m-1}-1)(m+1) \ge (2^m - 1)(m+1)$, contradiction! Hence **$f_m(2) \le 2m + 1$** and **$N_m(2m + 2) \ge 3$** for every $m \ge 4$.

---

## 3. Independent Audit of the Table 3 Census & Inclusion-Maximality of the $74$-Point $7^3$ Set

1. **Table 3 Census Audit:** Independently verified all 11 matrices ($M, B, A, T_1\dots T_8$): all have exact $\operatorname{rank}_{\mathbb{Q}}(T) = 4$ and fooling number $4$; only $M$ and $B$ are submatrices of incidence-plus-ones matrices, whereas all nine classes $A, T_1, \dots, T_8$ fail the structural test (and $T_2, T_3$ on $5\times 5$ with $16, 17 > 15$ ones and $T_5\dots T_8$ on $5\times 6$ with $19, 20 > 18$ ones violate the incidence-plus-ones density ceiling immediately!).
2. **Proposition 4 ($74$-Point Set in $\{0,\dots,6\}^3$):** Independently verified all $\binom{74}{3} = 64{,}824$ triples have nonzero integer cross product, confirmed $(x, y, z) \mapsto (x, z, y)$ reflection invariance, recorded exact $x$-slice profile $[9, 12, 10, 13, 10, 8, 12]$, and proved **inclusion-maximality**: every one of the $343 - 74 = 269$ remaining grid points is blocked by at least one collinear pair in the 74-point set.
