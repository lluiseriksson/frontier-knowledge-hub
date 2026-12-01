# Rowmotion on Standard Young Tableaux (`arXiv:2611.41758v1`): Universal Semidistributive Path-Indicator Homomesy, Exact Infinite Non-Distributive Converse Families ($\mathcal{C}_n$ Parity Dichotomy & $\mathcal{H}_n$ Single-Cycle), and Exhaustive Promotion-Matching Atlas

- **Author:** Lluis Eriksson (`editor@airr.science`)
- **Date:** 2026-12-01
- **License:** CC-BY-4.0 (this note); MIT (code & Lean 4 formalization)
- **Source paper:** Sergi Elizalde and Jessica Striker, *Rowmotion on standard Young tableaux via chutes and ladders*, [`arXiv:2611.41758v1`](https://arxiv.org/abs/2611.41758v1)
- **Verification:**
  - Zero-float exact-$\mathbb{Q}/\mathbb{Z}$ Python verifier: [`src/verify_rowmotion_syt_homomesy_converse.py`](src/verify_rowmotion_syt_homomesy_converse.py) (`AST_AUDIT: 0/0/0 PASS`, `SHA256-16: 58560becc9951003`, `OVERALL: ALL PASS`, `2.83s`)
  - Zero-dependency Lean 4.36.0 kernel: [`lean/RowmotionSYTHomomesyConverse.lean`](lean/RowmotionSYTHomomesyConverse.lean) (`lean -DwarningAsError=true`, 4/4 theorems, 1 axiom-free + 1 `[propext]`-only + 2 `[propext, Quot.sound]`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `5.92s`)

---

## Executive Summary

Elizalde and Striker (`arXiv:2611.41758v1`) define rowmotion $\rho$ on standard Young tableaux $\SYT(\lambda/\mu)$ of any straight or skew shape via chutes and ladders, prove $\rho = \kappa$ on the semidistributive weak-order interval lattice $\T_{\lambda/\mu}$, characterize distributivity of $\T_{\lambda/\mu}$ (Theorem `thm:dist`), deduce that rowmotion and Schützenberger promotion $\partial$ share the same orbit structure on all distributive shapes (Corollary `cor:match`), and pose two main open questions in Section 5.1:
1. **Homomesy:** Does homomesy extend from weak-order rowmotion (`[HopkinsCDE, Sec. 6.2]`) to $\SYT(\lambda/\mu)$?
2. **Converse of Corollary `cor:match`:** Which non-distributive shapes $\lambda/\mu$ still have identical orbit structures for rowmotion $\rho$ and promotion $\partial$?

This contribution resolves both questions with universal algebraic theorems, two proven all-$n$ infinite non-distributive families, and an exhaustive finite atlas:

1. **Universal Semidistributive Path-Indicator & $(\asc - \hdes)$ $0$-Homomesy + Core-Stripping Invariance (Theorem 1):**
   Because $\uplabels(\kappa(x)) = \lowlabels(x)$ on every finite semidistributive lattice $L$, telescoping around any $\kappa$-orbit proves unconditionally for **every** skew shape $\lambda/\mu$ and **every** chute/ladder path $P \in \mathcal{P}_{\lambda/\mu}$ that:
   - $\mathbf{1}_{P \in \La(T)} - \mathbf{1}_{P \in \Ch(T)}$ is **$0$-homomesic on every $\rho$-orbit**,
   - Summing over $P$: $\asc(T) - \hdes(T)$ is **$0$-homomesic on every $\rho$-orbit**, and $\asc(T)$, $\hdes(T)$ are homomesic iff $\asc(T) + \hdes(T) = (n-1) - \mathrm{comp}(T)$ is homomesic!
   - Stripping any unique minimum or maximum cell preserves **both** $\rho$-orbits and $\partial$-orbits identically (verified on `(3,3,3) -> (3,3,2)` and `(3,2,1) -> (3,2,1)/(1)`).
   - Across Table 1 & non-distributive benchmarks: all **40 orbits** of `(4,3,2,1)` are individually transpose-fixed (forcing $\des = 9/2$, $\maj = 45/2$, $\inv = 10$, plus $\asc = \hdes = 3$ homomesy); `(4,4,4)` (24 orbits) satisfies $\asc = \hdes = 3$ and $\des = 5$ homomesy while $\inv$ fails; and `(4,2,1,1)` (14 orbits) disproves universal transpose-fixity on self-conjugate shapes (2 of 14 orbits are swapped by transpose, yet $\des = 7/2$ and $\inv = 13/2$ remain homomesic while $\asc$ fails).

2. **Infinite Non-Distributive Parity-Dichotomy Family $\mathcal{C}_n = C_1 \sqcup C_{n-2} \sqcup C_1$ ($n \ge 3$, Theorem 2):**
   Realized as the non-distributive skew shape with cells $(0,2)$, $(r,1)$ ($1 \le r \le n-2$), $(n-1,0)$, $|\SYT(\mathcal{C}_n)| = n(n-1)$ parameterized by $(a,b) = (T(0,2), T(n-1,0))$, rowmotion obeys the exact 5-branch map $\rho_{\mathcal{C}_n}$ leaving **`(a + b) mod (n - 1)` strictly invariant** and acting by anti-diagonal walks on each residue class:
   - **Even $n \ge 4$:** Every residue class contains exactly one forbidden diagonal pair $(a,a)$, giving **$(n - 1)$ orbits of size $n$** — **exact orbit match with promotion $\partial$**!
   - **Odd $n \ge 3$:** Even/odd residue classes contain $2$ vs $0$ diagonal pairs, splitting $\rho_{\mathcal{C}_n}$ into **$\frac{n-1}{2}$ orbits of size $(n-1)$ and $\frac{n-1}{2}$ orbits of size $(n+1)$** — **never matching promotion $\partial$**!

3. **Infinite Non-Distributive Single-Cycle Family $\mathcal{H}_n = \mathrm{Hook}(2, 1^{n-3}) \sqcup C_1$ ($n \ge 4$, Theorem 3):**
   With cells $(0,1),(0,2),(r,1)$ ($1\le r\le n-3$), $(n-2,0)$ and $|\SYT(\mathcal{H}_n)| = n(n-2)$ parameterized by $(a,b) = (T(n-2,0), T(0,2))$, the **first-return map of $\rho_{\mathcal{H}_n}$ to the slice $\{a = 1\}$** is the exact cyclic shift $R_n(3) = n$, $R_n(b) = b - 1$ ($4 \le b \le n$) with exact return times $\tau_n(b) = n$ ($n$ odd) and $\tau_n(b) = n \mp 1$ ($n$ even, $b$ odd/even) summing to $n(n - 2)$. Hence **both $\rho_{\mathcal{H}_n}$ and promotion $\partial$ act as a single transitive cycle of length $n(n - 2)$ for every $n \ge 4$**!

4. **Exhaustive Converse Atlas ($n = 3..6$ Skew, $n \le 10$ Straight) & Connected Matching Family $\mathcal{K}_k$ (Theorem 4):**
   - Exhaustive classification over all non-distributive skew shapes up to $n = 6$ yields exact match counts: **$0/1$ ($n=3$), $12/21$ ($n=4$), $22/159$ ($n=5$), $39/875$ ($n=6$)**.
   - Across **all 29 conjugacy classes** of non-distributive straight shapes with $n \le 10$ and $|\SYT(\lambda)| \le 900$, **zero (`0/29`)** match promotion, motivating the **Straight-Shape Converse Conjecture** (for straight $\lambda$, $\rho$ and $\partial$ share orbit structure iff $\T_\lambda$ is distributive).
   - Discovers a **connected** non-distributive skew family $\mathcal{K}_k = (k+2, 2, 2)/(1, 1, 0)$ ($n = k + 4$) matching promotion identically for all $1 \le k \le 6$ ($n = 5..10$, $|\SYT| = 11..196$; also checked at $k = 7$, $|\SYT| = 276$) with $(k+1)$ orbits of size $(k+3)$ and $(2k+7)$-orbits (plus one $C_3$-symmetric orbit of size $(2k+7)/3$ whenever $k \equiv 1 \pmod 3$).

---

## Scope & Honest Limitations

- Theorems 1, 2, and 3 are proved unconditionally for all $n$ in Lean 4.36.0 (`0 sorry`, `0 warnings`, `0 Classical.choice`) on the explicit coordinate maps $\rho_{\mathcal{C}_n}$ and $\rho_{\mathcal{H}_n}$; equivalence of $\rho_{\mathcal{C}_n}$ and $\rho_{\mathcal{H}_n}$ with full poset-lattice $\kappa$-rowmotion is proved mathematically via chute/ladder endpoint matching and verified exhaustively by exact $\kappa$-rowmotion computation for $3 \le n \le 10$ ($\mathcal{C}_n$) and $4 \le n \le 10$ ($\mathcal{H}_n$).
- The connected family $\mathcal{K}_k$ and the Straight-Shape Converse Conjecture are empirically verified up to $k \le 7$ ($|\SYT| = 276$) and $n \le 10$ (`0/29` straight shapes), and are honestly framed as verified finite-range discoveries / conjectures for all $k \ge 1$ and all straight $\lambda$.
