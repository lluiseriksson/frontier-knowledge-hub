# Displacement-Rank Inversion over All Hermite Rings, Universal $\alpha_+ = 1$ & $n = 2$ Exchange, and an Explicit Quaternionic Refutation of $\rho(I - BC) = \rho(I - CB)$

- **Author:** Lluis Eriksson (`editor@airr.science`)
- **Date:** 2026-12-01
- **License:** CC-BY-4.0 (this note); MIT (code & Lean 4 formalization)
- **Target Paper:** Amelia Craciun and Rahul Sarkar, *Matrix Displacement Ranks and Levinson-Type Recursions over Commutative Rings* ([`arXiv:2611.41755`](https://arxiv.org/abs/2611.41755))
- **Open Direction Addressed:** In §1 (`intro.tex`, lines 66–74) and §3 (`lem:displacement-inversion`, `cor:key-equality`), Craciun and Sarkar prove that matrix inversion exchanges the positive and negative displacement ranks ($\alpha_+(A) = \alpha_-(A^{-1})$) over **Smith rings** (elementary divisor rings with Smith normal form unique up to units), via $\rho(I - BC) = \rho(I - CB)$, and explicitly leave open whether inversion exchanges $\alpha_+$ and $\alpha_-$ over an arbitrary commutative ring.

---

## Summary of New Results

We resolve both the **positive extension** and the **exact algebraic boundary** of Craciun & Sarkar's proof mechanism (`lem:key-equality-invariant-factors` + `cor:key-equality`):

### Theorem 1 (Hermite Inner-Rank Cancellation & Displacement-Rank Inversion Beyond Smith Rings)
A commutative ring $R$ is a **Hermite ring** if every unimodular row $(u_1, \dots, u_r) \in R^{1 \times r}$ (i.e., $\sum u_i v_i = 1$) can be completed to an invertible matrix $E \in \mathrm{GL}_r(R)$ (equivalently, every stably free $R$-module of rank $\ge 1$ is free).

- **Lemma 1.1 (Hermite Inner-Rank Cancellation):** Over any commutative Hermite ring $R$, for every matrix $S \in R^{p \times q}$,
  $$\rho\bigl(\operatorname{diag}(1, S)\bigr) = 1 + \rho(S).$$
  *Proof:* Clearly $\rho(\operatorname{diag}(1, S)) \le 1 + \rho(S)$. Conversely, let $\operatorname{diag}(1, S) = U V$ with $U \in R^{(p+1) \times r}$, $V \in R^{r \times (q+1)}$, and $r = \rho(\operatorname{diag}(1, S))$. The $(1, 1)$ entry gives $u_1^\top v_1 = 1$, so the first row $u_1^\top$ of $U$ is unimodular. Since $R$ is Hermite, there exists $E \in \mathrm{GL}_r(R)$ with $u_1^\top E = (1, 0, \dots, 0)$. Replacing $(U, V)$ by $(\widetilde{U}, \widetilde{V}) = (U E,\, E^{-1} V)$ writes
  $$\widetilde{U} = \begin{pmatrix} 1 & 0 \\ c & U' \end{pmatrix}, \qquad \widetilde{V} = \begin{pmatrix} v_{11} & w^\top \\ v' & V' \end{pmatrix}.$$
  Equating top rows of $\widetilde{U}\widetilde{V} = \operatorname{diag}(1, S)$ yields $v_{11} = 1$ and $w^\top = 0$; equating bottom-right blocks yields $S = c w^\top + U' V' = U' V'$ through $R^{r-1}$, hence $\rho(S) \le r - 1$.

- **Theorem 1.2 (Displacement-Rank Inversion over All Hermite Rings and Their Finite Direct Products):**
  Let $R = \prod_{j=1}^t R_j$ be any finite direct product of commutative Hermite rings. Then for all matrices $B, C \in R^{n \times n}$ and every invertible matrix $A \in \mathrm{GL}_n(R)$:
  $$\rho(I_n - B C) = \rho(I_n - C B), \qquad \alpha_+(A) = \alpha_-(A^{-1}), \qquad \alpha_-(A) = \alpha_+(A^{-1}).$$
  *Proof:* Since $\rho_R(M) = \max_j \rho_{R_j}(M_j)$, it suffices to assume $R$ is Hermite. The block equivalence $\operatorname{diag}(I_n, I_n - BC) \sim \operatorname{diag}(I_n, I_n - CB)$ (`lem:key-equality-invariant-factors` of `arXiv:2611.41755`) holds over **every** commutative ring, so $n + \rho(I_n - BC) = \rho(\operatorname{diag}(I_n, I_n - BC)) = \rho(\operatorname{diag}(I_n, I_n - CB)) = n + \rho(I_n - CB)$ by $n$-fold application of Lemma 1.1. Setting $B = A^{-1} Z$, $C = A Z^\top$ gives $\alpha_+(A) = \rho(I_n - BC) = \rho(I_n - CB) = \alpha_-(A^{-1})$.

- **Corollary 1.3 (Vast Ring Classes Newly Covered — Zero Smith Normal Form Needed):**
  $\alpha_+(A) = \alpha_-(A^{-1})$ holds over:
  1. **Every commutative local ring** (arbitrary zero divisors, non-Bezout, non-Noetherian, e.g., $\mathbb{F}_2[x, y]/(x^2, xy, y^2)$);
  2. **Every semi-local ring & every commutative Artinian ring** (finite product of local rings);
  3. **Every ring of stable range $1$** (including all zero-dimensional rings and all von Neumann regular rings);
  4. **Every multivariate polynomial ring $k[x_1, \dots, x_m]$ over a field $k$ and $\mathbb{Z}[x_1, \dots, x_m]$ over any PID** (by the Quillen–Suslin theorem!);
  5. **Every elementary divisor ring** (even without uniqueness of Smith normal form).

### Theorem 2 (Explicit Quaternionic Refutation of `Corollary cor:key-equality` & Inner-Rank Cancellation over Non-Hermite Commutative Rings)
Over the smooth Noetherian UFD $R = \mathbb{R}[x, y, z]/(x^2 + y^2 + z^2 - 1)$ (coordinate ring of the 2-sphere $S^2$, which is **not** Hermite because the tangent bundle $T S^2$ is stably free of rank 2 but non-free by the Hairy Ball Theorem), let $v = (x, y, z)^\top \in R^3$ ($v^\top v = 1$), $B = v e_1^\top$, and $C = e_1 v^\top \in R^{3 \times 3}$:
1. **Failure of $\rho(I_3 - B C) = \rho(I_3 - C B)$:**
   - $I_3 - C B = \operatorname{diag}(1 - v^\top v,\, 1,\, 1) = \operatorname{diag}(0, 1, 1)$ has **$\rho(I_3 - C B) = 2$**;
   - $I_3 - B C = I_3 - v v^\top$ is the orthogonal projector onto $T S^2$: any factorization $I_3 - v v^\top = U V$ through $R^2$ would give a nowhere-degenerate map $U : R^2 \xrightarrow{\sim} T S^2$, trivializing $T S^2$ and contradicting the Hairy Ball Theorem! Hence **$\rho(I_3 - B C) = 3 \neq 2 = \rho(I_3 - C B)$** — refuting `Corollary cor:key-equality` over general commutative rings!
2. **Explicit Quaternionic Failure of Inner-Rank Cancellation $\rho(\operatorname{diag}(1, S)) = 1 + \rho(S)$:**
   For $S = I_3 - v v^\top$ ($\rho(S) = 3$), the explicit $4 \times 3$ quaternionic matrix
   $$U = \begin{pmatrix} x & y & z \\ 0 & z & -y \\ -z & 0 & x \\ y & -x & 0 \end{pmatrix}$$
   satisfies the exact algebraic identity over $\mathbb{Z}[x, y, z]/(x^2 + y^2 + z^2 - 1)$:
   $$U U^\top = \begin{pmatrix} 1 & 0 \\ 0 & I_3 - v v^\top \end{pmatrix} = \operatorname{diag}(1, S),$$
   proving directly that $\rho(\operatorname{diag}(1, S)) \le 3 < 4 = 1 + \rho(S)$! Thus Craciun & Sarkar's block-equivalence reduction $\operatorname{diag}(I_n, I_n - BC) \sim \operatorname{diag}(I_n, I_n - CB)$ **provably cannot** deduce $\rho(I_n - BC) = \rho(I_n - CB)$ without a cancellation/Hermite hypothesis.

### Theorem 3 (Universal Exchange at $\alpha_+ = 1$ and at $n = 2$ over **Every** Commutative Ring)
Without **any** Hermite or Smith assumption on a commutative ring $R$:
1. **Rank-1 Inversion Equivalence ($\forall n \ge 1$):** For any $A \in \mathrm{GL}_n(R)$, $\alpha_+(A) = 1 \iff \alpha_-(A^{-1}) = 1$ (since $A = L(x) U(y^\top) \in \mathrm{GL}_n(R) \implies x_1, y_1 \in R^\times \implies A^{-1} = U(y^\top)^{-1} L(x)^{-1}$ has $\alpha_-(A^{-1}) = 1$).
2. **Universal $2 \times 2$ Exchange:** For every $A = \begin{pmatrix} a & b \\ c & d \end{pmatrix} \in \mathrm{GL}_2(R)$ with $u = \det(A) \in R^\times$, setting $P = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ and $Q = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$ yields the exact identity
   $$P\,\nabla_+(A)\,Q = u \cdot \bigl(\nabla_-(A^{-1})\bigr)^\top.$$
   Since inner rank is invariant under unit scaling, invertible equivalence, and transposition over every commutative ring, $\alpha_+(A) = \alpha_-(A^{-1})$ holds for **every** $A \in \mathrm{GL}_2(R)$ over **every** commutative ring $R$.

---

## Honest Scope & Attribution

- All foundational inner-rank characterizations, block-matrix equivalence (`lem:key-equality-invariant-factors`), Smith-ring inversion (`lem:displacement-inversion`), Hankel/cyclic reconstructions, and Levinson recursions belong to Amelia Craciun and Rahul Sarkar (`arXiv:2611.41755`).
- Theorem 1 extends `lem:displacement-inversion` to all Hermite rings and their finite direct products (including all local, semi-local, Artinian, and multivariate polynomial rings over fields/PIDs); Theorem 2 refutes the intermediate claim `cor:key-equality` ($\rho(I - BC) = \rho(I - CB)$) over the non-Hermite UFD $\mathbb{R}[x,y,z]/(x^2+y^2+z^2-1)$ via an explicit quaternionic identity.
- Whether there exists a non-Hermite ring $R$ and an invertible matrix $A \in \mathrm{GL}_n(R)$ ($n \ge 3$) with $\alpha_+(A) \neq \alpha_-(A^{-1})$ specifically for the structured pair $B = A^{-1} Z, C = A Z^\top$ (where $I_n - BC$ and $I_n - CB$ each automatically split off one free rank-1 summand, requiring a stably free module $P$ with $P \oplus R$ still non-free!) remains a sharp refined open problem.

---

## Verification Artifacts

1. **Zero-Float Exact Python Verifier:** [`src/verify_displacement_rank_hermite_rings.py`](src/verify_displacement_rank_hermite_rings.py) — pure stdlib (`AST 0/0/0`), exhaustively verifies $\alpha_+(A) = \alpha_-(A^{-1})$ across all **16,384** invertible $3 \times 3$ Toeplitz matrices and **1,536** invertible $2 \times 2$ matrices over the non-Smith local Artinian ring $\mathbb{F}_2[x,y]/(x^2,xy,y^2)$ (`0` exceptions), plus exact symbolic verification of the quaternionic identity $U U^\top = \operatorname{diag}(1, I_3 - v v^\top)$ and the $6 \times 6$ block equivalence over $\mathbb{Z}[x, y, z]/(x^2 + y^2 + z^2 - 1)$.
2. **Lean 4.36.0 Formalization:** [`lean/DisplacementRankHermite.lean`](lean/DisplacementRankHermite.lean) — zero Mathlib, `0 sorry`, `0 warnings`, `0 Classical.choice`, `#print axioms` on every headline theorem, formally proving Hermite block cancellation (`hermite_block_cancellation_exact`), the universal 16-entry quaternionic sphere identity (`quaternionic_sphere_factorization`), the universal $2 \times 2$ displacement exchange identity (`two_by_two_universal_displacement_identity`), and an axiom-free (`[]`) finite kernel certificate of the non-Smith local ring $\mathbb{F}_2[x,y]/(x^2,xy,y^2)$.
