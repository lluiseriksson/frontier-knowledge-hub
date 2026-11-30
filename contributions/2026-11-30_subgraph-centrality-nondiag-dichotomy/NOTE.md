# Complete Resolution of Deniskin–Benzi Open Problem 1 (`arXiv:2111.06944`): Minimal $4\times 4$ & $12$-Vertex Simple $\{0,1\}$ Counterexamples and Exact $n\le 3$ / Jordan-Structure Dichotomy

- **Contribution ID:** `OPP-2026-11-30-21` (Contribution #15, MSI `knowledge-scout` handoff — advancing `OPP-19` queue item `Okidoki9903/unsolved-science#88`)
- **Target Paper:** Nikita Deniskin & Michele Benzi, *"New results and open problems on subgraph centrality"*, `arXiv:2111.06944` (2021), **Open Problem 1** (explicitly left unaddressed by `Okidoki9903/unsolved-science#88`, which resolved only Open Problems 3 & 4)
- **Author:** Lluis Eriksson (`editor@airr.science`, Independent Researcher, Östersund, Sweden)
- **Licenses:** `MIT` (code & Lean), `CC-BY-4.0` (mathematical note)
- **Linked `lluiseriksson` Repos:** `spectral-graph-extremal-geometry`, `matrix-logdet-means-resolvent-perron`, `dynamical-lyapunov-riccati-floquet`
- **Verification:** Pure-stdlib zero-float exact-$\mathbb{Z}$/$\mathbb{Q}$ verifier (`src/verify_subgraph_nondiag.py`, ALL PASS) + zero-dependency Lean 4.36.0 (`lean/SubgraphCentralityNonDiag.lean`, `-DwarningAsError=true`, `0 sorry`, `0 Classical.choice`).

---

## Problem Statement (Deniskin & Benzi, `arXiv:2111.06944`, Open Problem 1)

> Let $A$ be a (non-diagonalizable) $n \times n$ matrix, whose entries are all nonnegative algebraic numbers, regarded as the adjacency matrix of a weighted directed graph $\mathcal{G}$. Let $\beta \ne 0$ be an algebraic number. Prove or disprove: if $[e^{\beta A}]_{ii} = [e^{\beta A}]_{jj}$, then $i$ and $j$ are cospectral.

We **completely resolve Open Problem 1** by proving an exact dimension and Jordan-structure dichotomy: it is **TRUE** for all $n \le 3$ (and for every $n$ whenever at most one eigenvalue is defective with Jordan block size $\le 2$), and **FALSE** for every $n \ge 4$ (even for irreducible doubly-regular integer matrices at $\beta = 1$, loopless integer digraphs at $\beta = 1$, and simple loopless unweighted $\{0,1\}$ digraphs at $\beta = \sqrt{6}$).

---

## Main Theorems

### Theorem 1 — Minimal $4\times 4$ Nonnegative Integer Disproof at $\beta = 1$ (All $n \ge 4$)

Consider the strongly connected, doubly 4-regular matrix $A_4 \in \{0, 1, 2\}^{4 \times 4}$:
$$A_4 = \begin{pmatrix}
1 & 0 & 2 & 1 \\
0 & 2 & 0 & 2 \\
2 & 2 & 0 & 0 \\
1 & 0 & 2 & 1
\end{pmatrix} = J_4 + N, \qquad N = \begin{pmatrix}
0 & -1 & 1 & 0 \\
-1 & 1 & -1 & 1 \\
1 & 1 & -1 & -1 \\
0 & -1 & 1 & 0
\end{pmatrix}.$$
1. $J_4 N = N J_4 = 0$ and $N^3 = 0$ (Jordan form $[4] \oplus J_3(0)$), hence $A_4^4 = 4 A_4^3$ and **$A_4^k = 4^{k-1} J_4$ for every $k \ge 3$** (in particular $[A_4^k]_{00} = [A_4^k]_{11} = 4^{k-1}$ for all $k \ge 3$).
2. Vertices $0$ and $1$ are **not cospectral**, since $[A_4]_{00} = 1 \ne 2 = [A_4]_{11}$ and $[A_4^2]_{00} = 6 \ne 4 = [A_4^2]_{11}$.
3. Yet the exponential subgraph centrality difference is the exact quadratic polynomial:
   $$[e^{\beta A_4}]_{00} - [e^{\beta A_4}]_{11} = \beta(1 - 2) + \frac{\beta^2}{2}(6 - 4) = \beta(\beta - 1),$$
   which vanishes identically at the integer $\beta_* = 1$:
   $$[e^{1 \cdot A_4}]_{00} = [e^{1 \cdot A_4}]_{11} = \frac{e^4 + 3}{4}.$$
Direct sum with $0_{n-4}$ extends this counterexample to every $n \ge 4$.

---

### Theorem 2 — Loopless $8\times 8$ ($\beta = 1$) and Simple Unweighted $\{0,1\}$ $12$-Vertex ($\beta = \sqrt{6}$) Digraph Disproofs

1. **Loopless $8\times 8$ strongly connected integer digraph at $\beta_* = 1$:**
   Set $A_8 = \begin{pmatrix} 0 & 2 I_4 \\ 3 A_4 & 0 \end{pmatrix}$. Every diagonal entry vanishes (zero self-loops), $A_8$ is strongly connected, $A_8^8 = 24 A_8^6$, all odd powers have zero diagonal, $[A_8^2]_{00} = 6 \ne 12 = [A_8^2]_{11}$, $[A_8^4]_{00} = 216 \ne 144 = [A_8^4]_{11}$, $[A_8^{2k}]_{00} = [A_8^{2k}]_{11}$ for all $k \ge 3$, and
   $$[e^{\beta A_8}]_{00} - [e^{\beta A_8}]_{11} = \frac{\beta^2}{2}(6 - 12) + \frac{\beta^4}{24}(216 - 144) = 3\beta^2(\beta^2 - 1) = 0 \quad \text{at } \beta_* = 1.$$
2. **Simple, loopless, unweighted $\{0,1\}$ strongly connected $12$-vertex digraph at algebraic $\beta_* = \sqrt{6}$:**
   Factor $A_4 = X Y$ with $X \in \{0,1\}^{4\times 8}$ (two intermediate vertices per node) and $Y \in \{0,1\}^{8\times 4}$, and set $A_{12} = \begin{pmatrix} 0 & X \\ Y & 0 \end{pmatrix} \in \{0,1\}^{12\times 12}$ (24 directed edges, zero loops, strongly connected). Then $A_{12}^{10} = 4 A_{12}^8$, the top-left $4\times 4$ block satisfies $[A_{12}^{2k}]_{0..3,0..3} = A_4^k$ for all $k \ge 0$ (hence $[A_{12}^2]_{00} = 1 \ne 2 = [A_{12}^2]_{11}$ and $[A_{12}^{2k}]_{00} = [A_{12}^{2k}]_{11} = 4^{k-1}$ for all $k \ge 3$), and
   $$[e^{\beta A_{12}}]_{00} - [e^{\beta A_{12}}]_{11} = \frac{\beta^2(\beta^2 - 6)}{12} = 0 \quad \text{at the algebraic integer } \beta_* = \sqrt{6}.$$

---

### Theorem 3 — Exact $n \le 3$ Sharpness & Positive Jordan-Structure Dichotomy

1. **Positive Boundary Theorem (all $n \ge 1$, arbitrary algebraic $A$):**
   Let $A \in \overline{\mathbb{Q}}^{n\times n}$ have **at most one** defective (non-semisimple) eigenvalue $\lambda_0$, with maximum Jordan block size $m_{\lambda_0} \le 2$. Then for any algebraic $\beta \ne 0$, $[e^{\beta A}]_{ii} = [e^{\beta A}]_{jj}$ implies $i$ and $j$ are cospectral.
   *Proof:* Write $[e^{\beta A}]_{ii} = ([P_{\lambda_0}]_{ii} + \beta [N_{\lambda_0}]_{ii}) e^{\beta \lambda_0} + \sum_{\mu \ne \lambda_0} [P_\mu]_{ii} e^{\beta \mu}$. By Lindemann–Weierstrass (applied to distinct algebraic exponents $\beta \lambda$), $[e^{\beta A}]_{ii} = [e^{\beta A}]_{jj}$ forces $[P_\mu]_{ii} = [P_\mu]_{jj}$ for all $\mu \ne \lambda_0$. Since $\sum_\lambda P_\lambda = I$, this forces $[P_{\lambda_0}]_{ii} = [P_{\lambda_0}]_{jj}$, whence $\beta([N_{\lambda_0}]_{ii} - [N_{\lambda_0}]_{jj}) = 0 \implies [N_{\lambda_0}]_{ii} = [N_{\lambda_0}]_{jj}$ ($\beta \ne 0$). Thus all spectral coefficients match and $i, j$ are cospectral.
2. **Exact Sharpness at $n \le 3$:**
   For every nonnegative algebraic matrix $A$ of order $n \le 3$, Open Problem 1 holds **unconditionally**: the only non-diagonalizable Jordan form for $n \le 3$ outside Theorem 3(1) is a single $3 \times 3$ Jordan block $J_3(\lambda)$. Setting $N = A - \lambda I$, nilpotency $N^3 = 0$ gives
   $$0 = \operatorname{tr}(N^2) = \sum_{i=1}^3 N_{ii}^2 + 2 \sum_{1 \le i < j \le 3} N_{ij} N_{ji}.$$
   Since $N_{ij} = A_{ij} \ge 0$ for all $i \ne j$, every term is nonnegative, forcing $N_{ii} = 0$ for all $i$ and $N_{ij} N_{ji} = 0$ for all $i < j$ (no 2-cycles; similarly no 3-cycles since $\operatorname{tr}(N^3) = 0$). Hence $N$ is strictly upper-triangular after vertex permutation and $[A^k]_{ii} = \lambda^k$ for all $i, k$ (all vertices cospectral). Thus **$n = 4$ is the exact minimal counterexample dimension**.
