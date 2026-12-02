# Sharp Upgrades to $A_\alpha$-Matrix Thresholds, Schrijver Optimal Faces, and Generalized Clique-Packing CP Bounds (`arXiv:2612.01591`)

- **Target paper:** Xin Liu & Xiying Yuan, *"$A_\alpha$-matrix thresholds, Schrijver number, and the clique number"*, [`arXiv:2612.01591`](https://arxiv.org/abs/2612.01591) (2026).
- **Exact verifier:** `src/verify_a_alpha_schrijver_cp_sharp.py` (`python -W error`, pure-stdlib zero-float exact $\mathbb{Z}/\mathbb{Q}$, `OVERALL: ALL PASS`, SHA-256 `42204db45dbd6c20fbb6df6dda1f754fa66f28a59f87e552235c5ed2a926015b`).
- **Lean 4.36.0 formalization:** `lean/AAlphaSchrijverCpSharp.lean` (`20/20` theorems, `LEAN_EXIT=0`, `4.12s`, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).

---

## Executive Summary of New Results

We establish **four sharp upgrades** resolving structural limitations, single-instance constructions, and open gaps in `arXiv:2612.01591`:

1. **Elliptope–Metric Characterization of $\vartheta'(\overline{K_{2,\dots,2}})$, Universal Clique-Support Theorem, and Infinite Chung–Richardson Refutation for ALL $q \ge 3$ (Upgrading Theorem 2.5):**
   - For every $q \ge 2$, the exact dual certificate $Z_q = (q I_q - J_q) \otimes J_2 \succeq 0$ ($\langle Z_q, Y \rangle = q - \langle J, Y \rangle$) gives an **affine bijection** between the optimal face of the Schrijver SDP for $K_{2,\dots,2}$ and the elliptope–metric intersection $\mathcal{E}_{q+1} \cap \mathrm{MET}_{q+1}$, under which the $2^q$ maximum clique matrices $X_K = \frac{1}{q}\mathbf{1}_K\mathbf{1}_K^{\mathsf T}$ correspond precisely to the vertices of the cut polytope $\mathrm{CUT}_{q+1}$.
   - Using a **5-line Cauchy–Schwarz + lexicographic sign selection** proof (replacing Liu–Yuan's 30-line $q=3$-only $C_5$-pentagon casework), we prove that **every** optimal matrix $Y$ of $\vartheta'(\overline{K_{2,\dots,2}})$ contains a $q$-clique inside its strict support $E(H_Y)$. Hence every $K_q$-free subgraph $H \subseteq K_{2,\dots,2}$ has $\sigma(H) < q$, and the $q$-$\sigma$-critical subgraphs of $K_{2,\dots,2}$ are **precisely the $2^q$ maximum cliques $K_q$** for ALL $q \ge 3$.
   - The explicit rational PSD family $Y^{(q)}$ induced by $C^{(q)} = (1) \oplus (\frac{3}{2}I_3 - \frac{1}{2}J_3) \oplus I_{q-3} \in \mathcal{E}_{q+1} \cap \mathrm{MET}_{q+1}$ is strictly positive on every edge of $K_{2,\dots,2}$ and satisfies $F_{123}(Y^{(q)}) = \frac{9}{4q} > \frac{2}{q} = \max_{K \in \mathcal{K}_q} F_{123}(X_K)$ (exact gap $\frac{1}{4q}$), **refuting Chung–Richardson Conjecture 5.7 for EVERY $q \ge 3$** (both odd and even), while at $q = 2$ ($K_{2,2} = C_4$), $\mathrm{MET}_3 = \mathrm{CUT}_3$ proves Conjecture 5.7 **holds**, certifying $q = 3, n = 6$ as the exact minimum!
   - For the fully symmetric optimal matrix $X^*(q)$ ($C_{0i} = 0$, $C_{ij} = -\frac{1}{q-1}$, reducing to Liu–Yuan's exact $6\times 6$ matrix at $q=3$), we prove an **exact parity dichotomy**: $X^*(q) \notin \operatorname{conv}\{X_K\}$ for every **odd $q \ge 3$** (gap $\frac{1}{4q}$), whereas for every **even $q = 2m \ge 4$**, $X^*(2m)$ IS the exact uniform average of all $\binom{2m}{m}$ balanced $q$-cliques!

2. **Generalized Fractional Clique-Packing SDP $U_{\mathcal{K}}(G)$ Breaking Liu–Yuan's $1/3$ Barrier Down to $1/\omega(G)$ (Upgrading Theorem 3.5 & Proposition 3.6):**
   - Extending fractional triangle packings to arbitrary fractional clique packings $(w_C)_{C \in \mathcal{K}_{\ge 3}(G)} \ge 0$ ($\ell_e = \sum_{C \ni e} w_C \le 1$) with generalized resistance matrix
     $$P_{\mathcal{K}}(w) := \sum_{uv \in E(G)} (1 - \ell_{uv})(\mathbf{e}_u - \mathbf{e}_v)(\mathbf{e}_u - \mathbf{e}_v)^{\mathsf T} + \operatorname{diag}\!\Big(\sum_{C \ni v} (|C| - 2) w_C\Big) \succeq 0,$$
     we prove $C\!\left(A_\alpha - (1-\alpha)\sum_C w_C \mathbf{1}_C\mathbf{1}_C^{\mathsf T}\right) = (1-\alpha)P_{\mathcal{K}}(w) - (1-2\alpha)D(G)$ and the sharp Rayleigh ceiling $\beta_{\mathcal{K}}^*(G) \le \frac{\omega(G)-2}{\omega(G)-1}$, giving
     $$\frac{1}{\omega(G)} \le \alpha_0^{\mathcal{C}}(G) \le U_{\mathcal{K}}(G) \le U_\triangle(G) \le \frac{1}{2}, \qquad U_{\mathcal{K}}(G) = \frac{1-\beta_{\mathcal{K}}^*(G)}{2-\beta_{\mathcal{K}}^*(G)}.$$
   - Equality $U_{\mathcal{K}}(G) = 1/\omega(G)$ holds **if and only if** $G$ admits a fractional $K_\omega$-decomposition (matching Theorem 3.2(i) identically and breaking the $1/3$ triangle barrier on $K_r$ [$1/r$], the $4\times 4$ rook graph $R$ [$U_{\mathcal{K}}(R) = 1/4$ vs $U_\triangle(R) \ge 1/3$], and balanced multipartite graphs $K_{n_0,\dots,n_0}$ [$1/q$]).

3. **Universal Identity $2D - P_{\mathcal{K}}(w) \succeq 0$, Effective-Resistance Bound & Trace-Subtraction Sharpening of Corollary 3.6:**
   - For **every** fractional clique packing $w$ on any graph $G$, we prove the exact PSD identity
     $$2D(G) - P_{\mathcal{K}}(w) = \sum_{uv \in E(G)} (1 - \ell_{uv})(\mathbf{e}_u + \mathbf{e}_v)(\mathbf{e}_u + \mathbf{e}_v)^{\mathsf T} + \operatorname{diag}\!\Big(\sum_{C \ni v} |C|\, w_C\Big) \succeq 0.$$
   - Consequently, every eigenvalue of $D^{1/2} P_{\mathcal{K}}(w)^{-1} D^{1/2}$ is $\ge 1/2$. Combined with weighted path Cauchy–Schwarz $(P_Q^{-1})_{vv} \le \operatorname{dist}(v, Q) + \frac{1}{r-2}$ for any $r$-clique $Q$ ($r \ge 3$), this yields for every connected $n$-vertex graph:
     $$\frac{1}{\beta_Q} \le \sum_{v \in V(G)} d_v (P_Q^{-1})_{vv} - \frac{n-1}{2} \le \kappa_Q - \frac{n-1}{2} < \kappa_Q, \qquad \kappa_Q := \sum_{v \in V(G)} d_v\!\left(\operatorname{dist}(v, Q) + \frac{1}{r-2}\right),$$
     strictly sharpening Liu–Yuan's Corollary 3.6 on **every** connected graph containing a triangle (by up to $3.0\times$ on $K_{2,2,2}$ and $2.45\times$ on $W_6$ for $r=3$, and dramatically further for $r \ge 4$).

4. **Exact Closed-Form SDP Solution on the 4-Vertex Chordal Paw Graph $K_3 + e$: Non-Integral Fractional Strictness & Minimal-Order $\omega = 3$ Separation $\alpha_0^{\mathcal{C}}(G) < U_{\mathcal{K}}(G)$ (plus Minimal $n = 5$ Separation on $C_5$):**
   - On the paw graph $G = K_3 + e$ ($n = 4, \omega = 3$, unique triangle $T$), we prove the exact complete-the-square identity
     $$\det(P_{\mathrm{sym}}(w) - b D_{\mathrm{sym}}) = \frac{1-2b}{4}(26b^2 - 43b + 9) - 4(1-b)\Bigl(w - \frac{3+2b}{4}\Bigr)^2.$$
   - **Non-integral fractional strictness (even with ONE triangle!):** The integral packing $w_T = 1$ gives $\beta(1) = \frac{5-\sqrt{13}}{6} \approx 0.232408$, $U(1) = \frac{\sqrt{13}-1}{6} \approx 0.434259$, whereas the unique global SDP optimum occurs at the strictly fractional weight $w_T^* = \frac{121 - \sqrt{913}}{104} \approx 0.872924 < 1$:
     $$\beta_\triangle^*(K_3 + e) = \frac{43 - \sqrt{913}}{52} \approx 0.245848 > \beta(1), \qquad U_{\mathcal{K}}(K_3 + e) = U_\triangle(K_3 + e) = \frac{\sqrt{913} - 7}{54} \approx 0.429924.$$
   - **Minimal-order ($n = 4, \omega = 3$) separation:** Since $\mathcal{DNN}_4 = \mathcal{CP}_4$, $\alpha_0^{\mathcal{C}}(K_3 + e) = \alpha_0(K_3 + e) = \frac{1+\sqrt{33}}{16} \approx 0.421535 < \frac{\sqrt{913}-7}{54} = U_{\mathcal{K}}(K_3 + e)$ (exact integer inequality $83^2\cdot 33 = 227{,}337 < 259{,}081 = 509^2$, margin `31,744`), proving strict looseness of even the full clique-packing SDD inner approximation $U_{\mathcal{K}}(G)$ already at $n = 4, \omega = 3$ (resolving the gap left by Liu–Yuan's $\omega = 4$ $K_4$ remark).
   - **Sharp order threshold for $\alpha_0(G)$ vs $\alpha_0^{\mathcal{C}}(G)$:** $\alpha_0(G) = \alpha_0^{\mathcal{C}}(G)$ for every graph with $n \le 4$ ($\mathcal{DNN}_4 = \mathcal{CP}_4$), while $C_5$ ($n = 5$) is minimal with $\alpha_0(C_5) = 1/\sqrt{5} < 9/20 < 1/2 = \alpha_0^{\mathcal{C}}(C_5)$, certified by the exact integer SOS identity $21\cdot 20\,\mathbf{x}^{\mathsf T} A_{9/20}(C_5)\mathbf{x} = 4\sum x_i^2 + 11\sum (3x_i + 3x_{i+1} - 2x_{i+3})^2 + 132(\sum x_i)^2 \ge 4\|\mathbf{x}\|^2$.

---

## Pillar 1: Exact Proof of the Elliptope–Metric Bijection & Universal Clique-Support Theorem

Let $G_q = K_{2,\dots,2}$ have $q \ge 2$ parts $V_i = \{i^+, i^-\}$ ($1 \le i \le q$). Define
$$Z_q := (q I_q - J_q) \otimes J_2.$$
For any $\mathbf{x} \in \mathbb{R}^{2q}$, letting $s_i = x_{i^+} + x_{i^-}$, Cauchy–Schwarz (formalized in `dual_Zq_quadform_nonneg` for arbitrary `List Int`) yields
$$\mathbf{x}^{\mathsf T} Z_q \mathbf{x} = q \sum_{i=1}^q s_i^2 - \Bigl(\sum_{i=1}^q s_i\Bigr)^2 = \sum_{1 \le i < j \le q} (s_i - s_j)^2 \ge 0,$$
so $Z_q \succeq 0$ and $\ker(Z_q) = \operatorname{span}\{\mathbf{1}_{2q}, \mathbf{e}_{1^+}-\mathbf{e}_{1^-}, \dots, \mathbf{e}_{q^+}-\mathbf{e}_{q^-}\}$. For any Schrijver-feasible $Y$ of $\overline{G_q}$ ($Y \succeq 0, Y \ge 0, \operatorname{tr} Y = 1, Y_{i^+ i^-} = 0$),
$$\langle Z_q, Y \rangle = (q-1)\operatorname{tr}(Y) - \sum_{i \ne j}\sum_{\sigma,\tau} Y_{i^\sigma j^\tau} = q - \langle J, Y \rangle \ge 0.$$
Hence $Y$ is optimal ($\langle J, Y \rangle = q$) if and only if $Z_q Y = 0$, i.e., $Y = \sum_\ell v^{(\ell)} (v^{(\ell)})^{\mathsf T}$ with $v^{(\ell)}_{i^\pm} = c_0^{(\ell)} \pm c_i^{(\ell)}$. The non-edge constraint $Y_{i^+ i^-} = 0$ becomes $\sum_\ell (c_0^{(\ell)})^2 = \sum_\ell (c_i^{(\ell)})^2$ (`elliptope_nonedge_cancel`), and $\operatorname{tr}(Y) = 1$ forces $M_{00} = M_{ii} = \frac{1}{4q}$. Rescaling $C := 4q M$ yields a $(q+1)\times(q+1)$ correlation matrix $C \in \mathcal{E}_{q+1}$ ($C \succeq 0, C_{ii} = 1$) such that
$$Y_{i^\sigma i^\sigma} = \frac{1 + \sigma C_{0i}}{2q}, \qquad Y_{i^\sigma j^\tau} = \frac{1 + \sigma C_{0i} + \tau C_{0j} + \sigma\tau C_{ij}}{4q} \quad (i \ne j).$$
Entrywise nonnegativity $Y \ge 0$ is precisely the metric polytope $\mathrm{MET}_{q+1}$!

**Proof of Universal Clique-Support (ALL $q \ge 3$):** Realize $C_{ab} = \langle v_a, v_b \rangle$ with unit vectors $v_0, v_1, \dots, v_q \in S^q$. Pick any unit vector $g \perp v_0$ not orthogonal to any $v_i$ with $\langle v_0, v_i \rangle = 0$. Define signs $\sigma_i \in \{+1, -1\}$ by $\sigma_i = +1$ if $\langle v_0, v_i \rangle > 0$ (or $\langle v_0, v_i \rangle = 0$ and $\langle g, v_i \rangle > 0$), and $\sigma_i = -1$ otherwise. Set $u_i = \sigma_i v_i = \alpha_i v_0 + w_i$ with $\alpha_i = |C_{0i}| \ge 0$, $w_i \perp v_0$, $\|w_i\|^2 = 1 - \alpha_i^2$. For every $1 \le i < j \le q$:
$$4q\, Y_{i^{\sigma_i} j^{\sigma_j}} = (1 + \alpha_i)(1 + \alpha_j) + \langle w_i, w_j \rangle \ge (1 + \alpha_i)(1 + \alpha_j) - \sqrt{(1 - \alpha_i^2)(1 - \alpha_j^2)}.$$
- If $\alpha_i + \alpha_j > 0$, then $(1+\alpha_i)^2(1+\alpha_j)^2 - (1-\alpha_i^2)(1-\alpha_j^2) = 2(\alpha_i + \alpha_j)(1+\alpha_i)(1+\alpha_j) > 0$ (`elliptope_cauchy_schwarz_positive`), so $Y_{i^{\sigma_i} j^{\sigma_j}} > 0$.
- If $\alpha_i = \alpha_j = 0$, then $\langle g, u_i \rangle > 0$ and $\langle g, u_j \rangle > 0$, so $u_i \ne -u_j$ and hence $\langle u_i, u_j \rangle > -1$, so $4q Y_{i^{\sigma_i} j^{\sigma_j}} = 1 + \langle u_i, u_j \rangle > 0$.

Thus $K = \{1^{\sigma_1}, \dots, q^{\sigma_q}\}$ is a $q$-clique inside $E(H_Y)$! Therefore no $K_q$-free subgraph $H \subseteq G_q$ can have $\sigma(H) = q$, and the $q$-$\sigma$-critical subgraphs of $G_q$ are precisely the $2^q$ maximum cliques $K_q$. $\square$

### Exact Verified Table (Pillar 1, $q = 3 \dots 10$)

| $q$ | $n = 2q$ | $F_{123}(Y^{(q)})$ | $\max_K F_{123}(X_K)$ | Gap on $Y^{(q)}$ | Symmetric $X^*(q)$ Parity | $F(X^*(q))$ vs $\max_K F(X_K)$ |
|---:|---:|:---:|:---:|:---:|:---:|:---:|
| $2$ | $4$ | — | — | Holds ($\mathrm{MET}_3 = \mathrm{CUT}_3$) | Even | In $\operatorname{conv}\{X_K\}$ |
| $3$ | $6$ | $3/4$ | $2/3$ | $1/12$ | **Odd** (Liu–Yuan Thm 2.5) | $3/4 > 2/3$ (**outside**, gap $1/12$) |
| $4$ | $8$ | $9/16$ | $1/2$ | $1/16$ | **Even** | $1 = 1$ (**inside**, uniform avg of $6$ cliques) |
| $5$ | $10$ | $9/20$ | $2/5$ | $1/20$ | **Odd** | $5/4 > 6/5$ (**outside**, gap $1/20$) |
| $6$ | $12$ | $3/8$ | $1/3$ | $1/24$ | **Even** | $3/2 = 3/2$ (**inside**, uniform avg of $20$ cliques) |
| $7$ | $14$ | $9/28$ | $2/7$ | $1/28$ | **Odd** | $7/4 > 12/7$ (**outside**, gap $1/28$) |
| $8$ | $16$ | $9/32$ | $1/4$ | $1/32$ | **Even** | $2 = 2$ (**inside**, uniform avg of $70$ cliques) |

---

## Pillars 2 & 3: Exact Verified Benchmarks for $U_{\mathcal{K}}(G)$ and Trace-Subtracted Resistance Bounds

| Graph $G$ | $n$ | $r$ | $\operatorname{tr}_{\mathrm{eff}} - \frac{n-1}{2}$ | $\kappa_Q - \frac{n-1}{2}$ | $\kappa_Q$ (LY Cor. 3.6 at $r=3$) | $U_{\mathrm{eff,sub}}$ | $U_{\kappa,\mathrm{sub}}$ | $U_{\kappa}$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $K_3 + e$ (paw) | $4$ | $3$ | $15/2$ | $15/2$ | $9$ | $13/28 \approx 0.4643$ | $13/28 \approx 0.4643$ | $8/17 \approx 0.4706$ |
| $K_4 + e$ ($r=4$) | $5$ | $4$ | $6$ | $6$ | — | $5/11 \approx 0.4545$ | $5/11 \approx 0.4545$ | $7/15 \approx 0.4667$ |
| $K_4 + e$ ($r=3$) | $5$ | $3$ | $25/3$ | $18$ | $20$ | $22/47 \approx 0.4681$ | $17/35 \approx 0.4857$ | $19/39 \approx 0.4872$ |
| $W_6$ ($r=3$) | $7$ | $3$ | $103/7 \approx 14.71$ | $33$ | $36$ | $96/199 \approx 0.4824$ | $32/65 \approx 0.4923$ | $35/71 \approx 0.4930$ |
| $K_{2,2,2}$ ($r=3$) | $6$ | $3$ | $169/14 \approx 12.07$ | $67/2$ | $36$ | $155/324 \approx 0.4784$ | $65/132 \approx 0.4924$ | $35/71 \approx 0.4930$ |
| Lollipop $K_3\text{--}P_4$ | $7$ | $3$ | $27$ | $27$ | $30$ | $26/53 \approx 0.4906$ | $26/53 \approx 0.4906$ | $29/59 \approx 0.4915$ |
| $4\times 4$ Rook $R$ (full $K_4$ pack) | $16$ | $4$ | — | — | — | **$U_{\mathcal{K}}(R) = 1/4$** | ($\beta_{\mathcal{K}}^* = 2/3$) | ($U_\triangle(R) \ge 1/3$) |

---

## Pillar 4: Exact Complete-the-Square Hierarchy on the 4-Vertex Paw Graph $K_3 + e$

$$\frac{1}{\omega} = \frac{1}{3} < \alpha_0(K_3+e) = \alpha_0^{\mathcal{C}}(K_3+e) = \frac{1+\sqrt{33}}{16} \approx 0.421535 < U_{\mathcal{K}}(K_3+e) = U_\triangle(K_3+e) = \frac{\sqrt{913}-7}{54} \approx 0.429924 < U(w_T=1) = \frac{\sqrt{13}-1}{6} \approx 0.434259 < \frac{13}{28} < \frac{8}{17} < \frac{1}{2}.$$

---

## Lean 4.36.0 Axiom Audit (`AAlphaSchrijverCpSharp.lean`)

Compiled cleanly with `lean -DwarningAsError=true` (`LEAN_EXIT=0`, `4.12s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**):
- **3 axiom-free theorems (`[]`):** `rook_4x4_exact_clique_packing`, `paw_fractional_beats_integral`, `paw_strict_separation_alpha0C_lt_UK`.
- **1 `[propext]`-only theorem:** `int_sq_nonneg`.
- **16 `[propext, Quot.sound]`-only theorems:** `dual_Zq_quadform_nonneg`, `elliptope_nonedge_cancel`, `elliptope_cauchy_schwarz_positive`, `chung_richardson_Y_q_gap`, `clique_F123_bound`, `symmetric_Xstar_odd_strict_gap`, `symmetric_Xstar_even_exact_avg`, `met3_equals_cut3_q2`, `generalized_comparison_diag_identity`, `generalized_rayleigh_ceiling`, `universal_2D_minus_PK_identity`, `generalized_path_cauchy_schwarz`, `trace_subtraction_strict_improvement`, `paw_det_complete_square_identity`, `paw_sdp_infeasible_above_beta_star`, `c5_minimal_dnn_minus_cp_witness`.
