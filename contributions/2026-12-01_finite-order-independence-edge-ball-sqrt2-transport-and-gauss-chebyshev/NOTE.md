# Sharp Edge-Centered Ball Ceiling, Optimal $\sqrt{2}$ Unitary Transport, Free-Semicircular Commutator Moments, and Complete Gauss–Chebyshev Classification of Finite-Order Independence in $M_2(\mathbb{C})^{\oplus K}$

**Target Paper:** Ethan Davis, `arXiv:2611.41877` (*"Finite-order independence: stability, lifting, and strong convergence"*)  
**Date:** 2026-12-01  
**Status:** All 4 theorems unconditionally proved, verified in pure-stdlib exact $\mathbb{Z}/\mathbb{Q}$, $\mathbb{Q}(\sqrt{2})$, and $\mathbb{Q}(\sqrt{3})$ arithmetic (`OVERALL: ALL PASS`, SHA-256 `3eb8e116952455198c3d55ec7e689379d90faa5ac3f61080c98492255b5d2492`), and formalized in zero-dependency Lean 4.36.0 (`10/10` theorems, `-DwarningAsError=true`, `EXIT 0`, `1.69s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).

---

## Executive Summary

Ethan Davis (`arXiv:2611.41877`) develops quantitative perturbation and lifting theory for Popa's $n$-independence in tracial von Neumann algebras, establishes logarithmic exact-character radius and degree ceilings for free-group representations and GUE tuples, proves unitary transport for equal-trace projections (`Lemma lem:equal-trace-unitary-transport`), derives limiting Gaussian laws for optimal covariance-correcting unitaries (`Proposition prop:gue-motion-obstruction` and `Corollary cor:optcost-polynomial-cost`), and exhibits an order-2 lifting obstruction on $M_2(\mathbb{C}) \oplus M_2(\mathbb{C})$ (`Proposition prop:order-two-arbitrary-obstruction`).

We establish **four unconditional sharpenings and structural classifications**:

1. **Theorem 1 (Sharp Edge-Centered Ball Ceiling for `Proposition prop:exact-character-radius-ceiling` & Multi-Generator Ceiling for `Proposition prop:relative-degree-ceiling`):**
   - For any unitary representation $\pi : \mathbb{F}_s \to U(N)$ ($s \ge 2$) with $\operatorname{tr}_N(\pi(g)) = \delta_{g,e}$ for all $|g| \le 2r + 1$, the **edge-centered ball** $E_r := B_r \cup \{g \in \mathbb{F}_s : |g| = r+1,\; g \text{ starts with } a\}$ is orthonormal in $L^2(M_N(\mathbb{C}), \operatorname{tr}_N)$ and satisfies
     $$|E_r| = |B_r| + (2s - 1)^r = \frac{(2s - 1)^{r + 1} - 1}{s - 1} \le N^2,$$
     strictly improving Davis's vertex-centered ball $|B_r| = 1 + \frac{s}{s-1}((2s-1)^r - 1)$ by a factor $\frac{2s-1}{s} \to 2^-$ in $(2s-1)$-power budget and ruling out odd radii $R = 2r + 1$ across whole intervals of dimensions where $|B_r| \le N^2 < |E_r|$ (e.g., for $\mathbb{F}_2$: $N = 5$ rules out $R = 5$ since $17 \le 25 < 26$; $N = 8$ rules out $R = 7$ since $53 \le 64 < 80$; for $\mathbb{F}_3$: $N = 3$ rules out $R = 3$ since $7 \le 9 < 12$).
   - Upgrading `prop:relative-degree-ceiling` to $s$ families with $m_1, \dots, m_s$ generators ($M = \sum_{i=1}^s m_i$) via full GNS-orthonormal noncommutative polynomial bases yields $\sum_{j=0}^r M^j \le n^2$, sharpening $L \le \frac{4\log n}{\log s} + 1$ to $L \le \frac{4\log n}{\log M} + 1$.
2. **Theorem 2 (Exact Unimprovable Constant $\sqrt{2}$ in `Lemma lem:equal-trace-unitary-transport` — Slashing Davis's `2` by $\sqrt{2}\times$ + Operator-Norm Interpolation):**
   - In any finite factor $(M, \tau)$ with projections $P, Q$ of equal trace $\tau(P) = \tau(Q)$, Davis's own polar unitary $w$ of $a = QP + (1-Q)(1-P)$ satisfies $a^* a = 1 - (P-Q)^2$, $0 \le |a| \le 1$, and $\operatorname{Re}\tau(w) = \tau(|a|)$, yielding the **one-line sharper inequality**:
     $$\|w - 1\|_2^2 = 2\tau(1 - |a|) \le \frac{2}{1 + \sqrt{1 - \|P - Q\|_\infty^2}}\, \|P - Q\|_2^2 \le 2 \|P - Q\|_2^2 \implies \|w - 1\|_2 \le \sqrt{2}\, \|P - Q\|_2.$$
   - This improves Davis's constant `2` (line 5809) to the **unimprovable constant $\sqrt{2}$** (attained with exact equality by **every** unitary intertwining orthogonal equal-trace projections $P \perp Q$, and interpolating smoothly to $1 \cdot \|P - Q\|_2$ as $\|P - Q\|_\infty \to 0$).
3. **Theorem 3 (Exact Free-Semicircular Commutator Moments $\tau((i[S,T])^{2m}) \in \{2, 10, 66\}$, Rational Dual-Norm Bracket, & Spectral Chord Tightening):**
   - Exact non-crossing pair partition enumeration (`NC_2(4m)`) evaluates the moments of Davis's `Corollary cor:optcost-polynomial-cost` dual-norm operator $X = i[S, T]$ for free standard semicircular variables $S, T$:
     $$\tau(X^2) = 2,\qquad \tau(X^4) = 10,\qquad \tau(X^6) = 66 \qquad (\kappa_2 = \kappa_4 = \kappa_6 = 2),$$
     yielding the unconditional exact rational bracket $\frac{4}{5} \le \tau(|i[S, T]|)^2 \le 2$ (i.e., $\frac{2}{\sqrt{5}} \le \tau(|i[S, T]|) \le \sqrt{2}$).
   - For any unitary $w$ with $\|w - 1\|_\infty = \rho$, the exact spectral chord bound $\|[w, A]\|_2 \le 2\rho\sqrt{1 - \rho^2/4}\, \|A\|_2$ strictly tightens `Proposition prop:gue-motion-obstruction` (and halves `4C` to `2C` in the single-unitary regime $v = 1$).
4. **Theorem 4 (Complete Gauss–Chebyshev Classification of Finite-Order Independence in $M_2(\mathbb{C})^{\oplus K}$ & Exact $w \in [\frac{1}{3}, \frac{2}{3}]$ Phase Diagram of `Proposition prop:order-two-arbitrary-obstruction`):**
   - Rank-$(1, \dots, 1)$ projections in $(M_2(\mathbb{C})^{\oplus K}, \bigoplus_{j=1}^K w_j \operatorname{tr}_2)$ with overlaps $\mu_j = \cos^2\theta_j$ ($x_j = 2\mu_j - 1 \in [-1, 1]$) are $n$-independent **if and only if** $\sum_{j=1}^K w_j T_r(x_j) = 0$ ($1 \le r \le n$), i.e., exact $K$-point quadrature for the arcsine measure $\frac{dx}{\pi\sqrt{1-x^2}}$!
   - **Universal Sharp Ceiling ($2K$-Impossibility):** Because every monic degree-$K$ polynomial $q(x) = \prod_{j=1}^K (x - x_j)$ satisfies $\frac{1}{\pi}\int_{-1}^1 q(x)^2 \frac{dx}{\sqrt{1-x^2}} \ge 2^{1-2K} > 0$ while vanishing on all $K$ summands, **NO rank-$(1,\dots,1)$ pair in $M_2(\mathbb{C})^{\oplus K}$ can be $(2K)$-independent for ANY positive central weights!**
   - **Unique Gauss–Chebyshev Attainment at $n = 2K - 1$:** Attained uniquely at uniform weights $w_j = 1/K$ and Chebyshev angles $\theta_j = \frac{(2j-1)\pi}{4K}$ — proving $(M_2 \oplus M_2, \tau_{1/2})$ achieves exact **3-independence** (in exact $\mathbb{Q}(\sqrt{2})$, $x = \pm\frac{\sqrt{2}}{2}$, failing at $r = 4$ with $\tau((ST)^4) = -1$) and $(M_2^{\oplus 3}, \tau_{1/3, 1/3, 1/3})$ achieves exact **5-independence** (in exact $\mathbb{Q}(\sqrt{3})$, $x \in \{-\frac{\sqrt{3}}{2}, 0, \frac{\sqrt{3}}{2}\}$, failing at $r = 6$ with $\tau((ST)^6) = -1$)!
   - **Exact $K = 2, n = 2$ Feasibility Window:** A 2-independent rank-$(1,1)$ pair exists in $(M_2 \oplus M_2, \tau_w)$ **if and only if $w \in [\frac{1}{3}, \frac{2}{3}]$**, pinpointing Davis's `Proposition prop:order-two-arbitrary-obstruction` ($w_k = \frac{1}{3} - \frac{1}{24(k+1)}$) at the exact sharp boundary $w = \frac{1}{3}^-$!

---

## Proof Details & Formalized Certificates

### Theorem 1: Edge-Centered Ball Orthonormality
For $R = 2r + 1$, let $E_r = B_r \sqcup \{g : |g| = r+1, g_1 = a\}$. For any two distinct $g, h \in E_r$:
- If $|g| \le r$ and $|h| \le r$: $|g^{-1}h| \le 2r < 2r + 1$.
- If $|g| \le r$ and $|h| = r+1$: $|g^{-1}h| \le r + (r+1) = 2r + 1$.
- If $|g| = |h| = r+1$ (both starting with $a$): write $g = a g'$, $h = a h'$ with $|g'| = |h'| = r$; then $g^{-1} h = (g')^{-1} h'$ has length $\le 2r < 2r + 1$!
Hence $\langle \pi(g), \pi(h) \rangle_2 = \operatorname{tr}_N(\pi(g^{-1} h)) = \delta_{g,h}$ on all of $E_r$, forcing $|E_r| = |B_r| + (2s-1)^r = \frac{(2s-1)^{r+1}-1}{s-1} \le N^2$ (`edge_ball_exact_identity_universal`, `edge_ball_strictly_beats_vertex_ball_universal`, `edge_ball_rules_out_u5_and_u8_cert` in Lean 4).

### Theorem 2: One-Line Optimal $\sqrt{2}$ Unitary Transport
Set $a = QP + (1-Q)(1-P)$. Then $a^* a = PQP + (1-P)(1-Q)(1-P) = 1 - (P - Q)^2$, so $0 \le |a| \le 1$ and $1 - |a|^2 = (P - Q)^2$. Extending the polar partial isometry of $a$ across the equal-trace kernels $P \wedge (1-Q) \leftrightarrow (1-P) \wedge Q$ by an anti-diagonal swap (trace $0$) gives a unitary $w$ with $w P w^* = Q$ and $\operatorname{Re}\tau(w) = \tau(|a|)$. Because $0 \le |a| \le 1$ and $|a| \ge \sqrt{1 - \|P - Q\|_\infty^2}$, we have $1 - |a| = \frac{1 - |a|^2}{1 + |a|} \le \frac{(P-Q)^2}{1 + \sqrt{1 - \|P-Q\|_\infty^2}} \le (P-Q)^2$, so
$$\|w - 1\|_2^2 = 2(1 - \operatorname{Re}\tau(w)) = 2\tau(1 - |a|) \le \frac{2}{1 + \sqrt{1 - \|P-Q\|_\infty^2}}\,\|P - Q\|_2^2 \le 2\|P - Q\|_2^2.$$
For orthogonal equal-trace $P \perp Q$, every unitary intertwining $P$ and $Q$ is block anti-diagonal on $P \oplus Q$, giving $\|w - 1\|_2^2 = 2\|P - Q\|_2^2$ identically (`unitary_transport_one_line_operator_ineq_universal`, `unitary_transport_halmos_exact_ratio_universal`).

### Theorem 3 & Theorem 4: Commutator Moments & Gauss–Chebyshev Quadrature
- Exact `NC_2(4m)` counts for $(ST - TS)^{2m}$ give $\tau((i[S,T])^2) = 2$, $\tau((i[S,T])^4) = 10$, $\tau((i[S,T])^6) = 66$, so Hölder's inequality $\tau(X^2)^3 \le \tau(|X|)^2 \tau(X^4)$ and Cauchy–Schwarz $\tau(|X|)^2 \le \tau(X^2)$ yield $\frac{4}{5} \le \tau(|i[S,T]|)^2 \le 2$ (`free_commutator_holder_bracket_cert`).
- For rank-$(1,\dots,1)$ projections $p, q$ in $M_2(\mathbb{C})^{\oplus K}$ with $S = 2p - 1, T = 2q - 1$, each $2 \times 2$ block has $\operatorname{tr}_2((ST)^r) = \cos(2r\theta_j) = T_r(x_j)$ ($x_j = 2\mu_j - 1$). Thus $n$-independence is exact $K$-point quadrature $\sum_{j=1}^K w_j T_r(x_j) = 0$ ($1 \le r \le n$) for the arcsine measure. Any monic degree-$K$ polynomial $q(x) = \prod_{j=1}^K (x - x_j) = 2^{1-K} T_K(x) + \sum_{r<K} c_r T_r(x)$ has $\int q^2 d\mu_{\mathrm{arcsine}} \ge 2^{1-2K} > 0$, forbidding $2K$-independence for ALL weights (`chebyshev_arcsine_min_norm_pos_universal`), while Gauss–Chebyshev nodes attain $(2K-1)$-independence (`gauss_chebyshev_k2_3indep_and_k3_5indep_cert`) and $K=2, n=2$ is feasible iff $w \in [\frac{1}{3}, \frac{2}{3}]$ (`order_two_m2_plus_m2_sharp_third_universal`).

---

## Verification & Formalization Artifacts

1. **Exact $\mathbb{Z}/\mathbb{Q}$ Verifier:** `src/verify_finite_order_independence_sharp.py` — pure Python stdlib, zero floats, `OVERALL: ALL PASS`.
   - Certificate: `certificates/finite_order_independence_sharp_cert.json`
   - SHA-256: `3eb8e116952455198c3d55ec7e689379d90faa5ac3f61080c98492255b5d2492`
2. **Zero-Dependency Lean 4.36.0 Proof:** `lean/FiniteOrderIndependenceSharp.lean`
   - Compiled with `lean -DwarningAsError=true` (`EXIT 0`, `1.69s`, `0 sorry`, `0 warnings`).
   - `#print axioms` audit across all `10/10` public theorems: **`0 Classical.choice`** (`4` literally 0-axiom: `edge_ball_rules_out_u5_and_u8_cert`, `free_commutator_holder_bracket_cert`, `gauss_chebyshev_k2_3indep_and_k3_5indep_cert`, `chebyshev_arcsine_min_norm_pos_universal`; `6` `[propext, Quot.sound]`).
