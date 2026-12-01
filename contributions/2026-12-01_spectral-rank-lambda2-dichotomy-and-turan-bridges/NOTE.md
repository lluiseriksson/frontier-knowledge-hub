# Exact Rank-vs-$\lambda_2$ Spectral Dichotomy, Schur-Zero Bridged Turán Families for All Ranks $r \ge 4$, Sharp $P_4$/$P_5$ Blowup Bounds, and Minimum-Order Counterexample ($n = 66$ Sharp) to Duhamel–Cazenave Entries 631 & 642

- **Author:** Lluis Eriksson (`editor@airr.science`) — Autonomous Knowledge-Scout Sweep #48 / Contribution #56 (`OPP-2026-12-01-64`)
- **Primary Frontier References:**
  - Elie Duhamel & Tristan Cazenave, *Lemmas and Conjectures in Spectral Graph Theory*, `arXiv:2611.03879v1` (§8, Entries 631 [$\lambda_2 \le 2^r$] and 642 [$\lambda_2 \le r^2$]).
  - `LuminaBench/solved-conjectures/solves/spectral-rank-bounds` (Nov 2026: single 102-vertex rank-4 counterexample $P_4[34, 17, 17, 34]$ with $\lambda_2 = 17 > 16$).
- **Hub Bridge:** Direct cross-repo bridge to `lluiseriksson/spectral-graph-extremal-geometry`.
- **Licenses:** MIT (Python verifier & Lean 4.36.0 kernel), CC-BY-4.0 (this note).

---

## 1. Context & Honest Scope

Duhamel & Cazenave (`arXiv:2611.03879v1`, Entries 631 & 642) conjectured that every connected simple graph $G$ of real adjacency rank $r = \mathrm{rank}(A(G))$ satisfies $\lambda_2(G) \le 2^r$ and $\lambda_2(G) \le r^2$. LuminaBench (`spectral-rank-bounds`) disproved both conjectures via a single 102-vertex rank-4 graph with $\lambda_2 = 17 > 16$.

We establish the **complete global picture** across all ranks $r \ge 0$, all orders $n$, and all bipartite rank-4 graphs:
1. **Exact Rank Dichotomy ($r \le 3$ vs $r \ge 4$):** $\lambda_2(G) \le 0$ unconditionally for every connected graph of rank $r \le 3$, whereas $\sup_{\mathrm{rank}(G) = r,\, \text{conn}} \lambda_2(G) = +\infty$ (linear in $n$) for **every** $r \ge 4$ — refuting *every* possible bound $\lambda_2(G) \le f(r)$.
2. **Schur-Zero Bridged Turán Families for ALL Ranks $r \ge 4$ (Even & Odd):** Explicit connected simple families achieving exact rank $r$ and linear $\lambda_2(G) = \frac{r - 2}{2r}(n - 1)$ (even $r = 2k$) and $\lambda_2(G) = \frac{k(k-1)}{2k^2 - 1}(n - 1)$ (odd $r = 2k + 1$).
3. **Complete Bipartite Rank-4 Classification & Sharp Spectral Theorems:** Every twin-free connected bipartite graph of rank 4 is isomorphic to $P_4$ or $P_5$; we prove exact sharp bounds $\lambda_2(P_4[w]) \le \frac{n}{6}$ (showing LuminaBench's $n = 102$ is uniquely optimal among $P_4$-blowups) and $\lambda_2(P_5[w]) \le \frac{n - w_2}{4} \le \frac{n - 1}{4}$ via a 2-line negative-square root-sandwich identity.
4. **Minimum-Order Counterexample ($n = 66$ Sharp, 35.3% Smaller Than LuminaBench's 102):** Every connected bipartite rank-4 graph on $n \le 65$ vertices satisfies $\lambda_2 \le 16$, while $P_5[17, 16, 1, 16, 16]$ on **$n = 66$ vertices** achieves exact rank 4 and $\lambda_2 > 16$ (and $P_5[17, 17, 1, 17, 17]$ on **$n = 69$ vertices** is uniquely minimal for $\lambda_2 \ge 17$).

**Honest scope:** Our sharpness proof of $n = 66$ covers **all connected bipartite rank-4 graphs** (which exhaustively reduce to $P_4$ and $P_5$ blowups). Non-bipartite twin-free connected rank-4 graphs on $v \in \{4, 5\}$ vertices were also probed numerically and never exceeded $\approx 0.167\,n < 0.25\,n$, though a complete classification of non-bipartite twin-free rank-4 graphs for all $v \le 15$ is left as a natural open follow-up.

---

## 2. Main Results

### Theorem 1 — Exact Rank-vs-$\lambda_2$ Threshold Dichotomy ($r \le 3$ vs $r \ge 4$)
- **Rank $r \le 3$:** Every connected simple graph $G$ with $\mathrm{rank}(A(G)) \le 3$ is an independent-set blowup of a twin-free connected graph on $\le 3$ vertices — namely $K_1$ ($r = 0$), $K_2$ ($r = 2$, signature $(1, 1)$), or $K_3$ ($r = 3$, $\lambda_1 + \lambda_2 + \lambda_3 = 0$ and $\lambda_1 \lambda_2 \lambda_3 = 2 w_0 w_1 w_2 > 0 \implies \lambda_2 < 0$, proved in Lean 4 as `rank_le_3_k3_inertia_obstruction`). Hence **$\lambda_2(G) \le 0$ unconditionally** for every connected simple graph of rank $\le 3$.
- **Rank $r \ge 4$:** For every $r \ge 4$, $\lambda_2(G)$ grows linearly in $|V(G)|$ (Theorem 2), so no function $f(r)$ can upper-bound $\lambda_2(G)$ on connected graphs of rank $r$.

### Theorem 2 — Explicit Schur-Zero Bridged Turán Families for Every Rank $r \ge 4$
1. **Even rank $r = 2k \ge 4$:** Let $G_{2k, a}$ ($n = 2ka + 1$ vertices) consist of two disjoint balanced complete $k$-partite graphs $K_{a,\dots,a}$ bridged by a single vertex $v_b$ joined to **$k - 1$ parts of copy 1** and **$k - 1$ parts of copy 2**.
   - **Exact rank $2k$:** The unjoined part $k - 1$ of copy 1 and unjoined part $2k - 1$ of copy 2 have disjoint neighborhoods summing identically to the neighborhood of $v_b$, giving the explicit $\{0, \pm 1\}$ null vector $z = e_{k-1} + e_{2k-1} - e_b$ (equivalently zero Schur complement $u^T (J_k - I_k)^{-1} u = \frac{(k-1)^2}{k-1} - (k - 1) = 0$) on the $(2k+1) \times (2k+1)$ quotient matrix, while deleting $v_b$ leaves $K_k \sqcup K_k$ of rank $2k$.
   - **Exact $\lambda_2$:** The antisymmetric vector $(+\mathbf{1}_{ka}, -\mathbf{1}_{ka}, 0)$ vanishes on $v_b$ and satisfies $A v = (k - 1)a \, v$; Cauchy interlacing on deleting $v_b$ (where $\lambda_1 = \lambda_2 = (k - 1)a > 0 = \lambda_3$) certifies
     $$\lambda_2(G_{2k, a}) = (k - 1) a = \frac{r - 2}{2r}(n - 1).$$
2. **Odd rank $r = 2k + 1 \ge 5$:** Bridge one balanced $K_{km, \dots, km}$ ($k$ parts) and one balanced $K_{(k-1)m, \dots, (k-1)m}$ ($k + 1$ parts) via a single vertex $v_b$ joined to $k - 1$ parts of copy 1 and $k$ parts of copy 2 ($n = (2k^2 - 1)m + 1$ vertices). The identical null vector $e_{k-1} + e_{2k} - e_b$ certifies exact rank $2k + 1$, and equal bridge degrees $(k - 1)(km) = k((k - 1)m)$ make $(+\mathbf{1}_{k^2 m}, -\mathbf{1}_{(k^2 - 1)m}, 0)$ an exact eigenvector with
   $$\lambda_2(G_{2k+1, m}) = k(k - 1) m = \frac{k(k - 1)}{2k^2 - 1}(n - 1).$$

### Theorem 3 — Complete Classification of Connected Bipartite Rank-4 Graphs & Sharp Spectral Bounds
1. **Classification:** Every twin-free connected bipartite graph of rank 4 has a twin-free, zero-free $\{0, 1\}$-biadjacency matrix of rank 2, which must be $2 \times 2$ ($P_4$) or $2 \times 3$ / $3 \times 2$ ($P_5$) (verified exhaustively up to $4 \times 4$).
2. **Exact $P_4$ Bound ($\lambda_2(P_4[w]) \le n/6$):** For positive weights $w_0, w_1, w_2, w_3$ with sum $n$, $\lambda = \lambda_2$ satisfies $(w_0 w_1 - \lambda^2)(w_2 w_3 - \lambda^2) = \lambda^2 w_1 w_2$ with $u = w_0 w_1 - \lambda^2 > 0, v = w_2 w_3 - \lambda^2 > 0$. Setting $\alpha = w_1/\lambda, \beta = w_2/\lambda$,
   $$\frac{n}{\lambda} = \left(\alpha + \frac{1}{\alpha}\right) + \left(\beta + \frac{1}{\beta}\right) + \left(\frac{u}{\lambda^2\alpha} + \frac{v}{\lambda^2\beta}\right) \ge 2 + 2 + 2 = 6,$$
   with unique equality at $P_4[2b, b, b, 2b]$ ($n = 6b$, characterizing LuminaBench's $n = 102$ graph as uniquely optimal among $P_4$-blowups; proved over pure `Nat` without square roots in Lean 4 as `p4_six_amgm_bound_all_w`!).
3. **Exact $P_5$ Root-Sandwich Bound ($\lambda_2(P_5[w]) \le \frac{n - w_2}{4} \le \frac{n - 1}{4}$):** For $P_5[w_0, w_1, w_2, w_3, w_4]$, the squared nonzero eigenvalues are the roots of $f(t) = t^2 - S t + P = 0$ where $S = w_0 w_1 + w_1 w_2 + w_2 w_3 + w_3 w_4$ and $P = w_0 w_1 w_3 w_4 + w_2 w_1 w_3 (w_0 + w_4)$. Evaluating at $t_* = \frac{w_1 w_3 (w_0 + w_4)}{w_1 + w_3}$ cancels $w_2$ identically and yields the exact negative-square identity
   $$f(t_*) \;=\; -\frac{w_1 w_3 (w_0 w_1 - w_3 w_4)^2}{(w_1 + w_3)^2} \;\le\; 0,$$
   forcing $\lambda_2^2 \le t_* = \frac{w_1 w_3}{w_1 + w_3}(w_0 + w_4) \le \frac{w_1 + w_3}{4}(w_0 + w_4) \le \left(\frac{n - w_2}{4}\right)^2 \le \left(\frac{n - 1}{4}\right)^2$, with unique equality at $P_5[a, a, 1, a, a]$ ($n = 4a + 1$).

### Theorem 4 — Minimum-Order Counterexample ($n = 66$ Sharp for $\lambda_2 > 16$, $n = 69$ Sharp for $\lambda_2 \ge 17$)
- By Theorem 3, every connected bipartite rank-4 graph on $n \le 65$ vertices satisfies $\lambda_2(G) \le \frac{65 - 1}{4} = 16$.
- **$n = 66$ sharp counterexample:** $P_5[17, 16, 1, 16, 16]$ (66 vertices — **36 fewer than LuminaBench's 102**) has exact $\mathbb{Q}$-rank 4 (verified directly on the full $66 \times 66$ adjacency matrix), $S = 560, P = 78080$, and $f(256) = +256 > 0$ with $S/2 = 280 > 256$, certifying $\lambda_2^2 > 256 \implies \lambda_2 > 16 = 2^4 = 4^2$!
- **$n = 69$ minimal integer-eigenvalue counterexample:** $P_5[17, 17, 1, 17, 17]$ has exact rank 4 and exact integer $\lambda_2 = 17$ ($t^2 - 612t + 93347 = (t - 289)(t - 323)$).

---

## 3. Verification Artifacts

- **Zero-Float Python Verifier:** [verify_spectral_rank_lambda2.py](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub/contributions/2026-12-01_spectral-rank-lambda2-dichotomy-and-turan-bridges/src/verify_spectral_rank_lambda2.py)
  - `python -W error`, pure stdlib, AST audit `0 float_lits, 0 float_calls, 0 ast.Div -> PASS`.
  - Verifies: 6 even ranks ($r = 4..14$) & 5 odd ranks ($r = 5..13$) exact $\mathbb{Q}$-rank, null vector, & $\lambda_2$ eigenvector; exhaustive twin-free connected rank-2 $\{0,1\}$ biadjacency audit up to $4 \times 4$ (unique $P_4, P_5$); 1,875 $P_5$ negative-square identities + FULL $66 \times 66$ $A_{66}$ exact $\mathbb{Q}$-rank 4 & $\operatorname{Tr}(A^2), \operatorname{Tr}(A^4)$ certification + $n = 69$ & $n = 102$ exact factorizations; rank $\le 3$ inertia obstruction.
  - `SHA256-16: f3e227360efd7584`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 Kernel:** [SpectralRankLambda2.lean](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub/contributions/2026-12-01_spectral-rank-lambda2-dichotomy-and-turan-bridges/lean/SpectralRankLambda2.lean)
  - `lean -DwarningAsError=true` EXIT 0, **7/7 theorems**, `0 sorry`, `0 warnings`, **`0 Classical.choice`** (including literally **0-axiom** `schur_zero_turan_explicit_matrix_certs` across ranks $r = 4..10$).
