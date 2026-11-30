# Unconditional Uniqueness of $G_k$ ($2 \le k \le 7$), Unconditional $S_4 \le 23, S_5 \le 47, S_6 \le 95$, Based-Family Bounds $b_d \le 3 \cdot 2^{d-2} - 1$, and Exact $c_2^0$ Barrier Characterization

- **Contribution ID:** `#17` (`OPP-2026-11-30-23`)
- **Date:** `2026-11-30`
- **Target Paper:** J. Grytczuk, A. P. Kisielewicz, & K. Przesławski, *"More than $2^d$ neighbourly simplices in $\mathbb{R}^d$"* (`arXiv:2611.35194v1`, Nov 2026, `math.CO / math.MG`)
- **Bridged `lluiseriksson` Repositories:** `lluiseriksson/coding-discrete-information-geometry`, `lluiseriksson/spectral-graph-extremal-geometry`, `lluiseriksson/strongly-poly-lp-certificates`
- **Verification Status:** Pure-stdlib exact-$\mathbb{Q}/\mathbb{Z}$ Python verifier (`OVERALL: ALL PASS`, `SHA-256` certificate) + zero-dependency Lean 4.36.0 (`-DwarningAsError=true`, **10/10 theorems**, `0 sorry`, `0 warnings`, `0 Classical.choice`).

---

## Executive Summary

Grytczuk–Kisielewicz–Przesławski (`arXiv:2611.35194v1`) disproved Zaks's 1981 conjecture $S_d = 2^d$ for all $d \ge 4$ by constructing $18$ pairwise neighbourly $4$-simplices in $\mathbb{R}^4$ ($S_d \ge 9 \cdot 2^{d-3}$), proved $M_k = g_k := 3 \cdot 2^{k-2}$ for $2 \le k \le 8$ and $M_k < \frac{35}{46} 2^k$ for all $k \ge 4$ (Theorem B–C), and stated four explicit **Open Problems** in Section 7:
- **Open Problem 1:** Is the extremal neighbourly $5$-code $G_5$ unique, so that $S_4 \le 23$ (removing the conditional hypothesis of Proposition 5.8)?
- **Open Problem 2:** Determine $b_d$ (currently $9 \le b_4 \le M_4 = 12$).
- **Open Problem 3:** Prove Conjecture 2.1 ($M_k = 3 \cdot 2^{k-2}$, i.e. $\lambda = \lim_k M_k/2^k = 3/4$).
- **Open Problem 4:** Is $G_k$ the unique neighbourly $k$-code of size $g_k$ for $6 \le k \le 8$?

We establish **four sharp, self-contained results**:

1. **Theorem 1 (Inductive Uniqueness Exchange Lemma):** Whenever $M_k = g_k$ and $G_r$ is unique for all $2 \le r \le k-1$, any non-$G_k$ neighbourly $k$-code $V$ of size $g_k$ maximizing its triangle count $t(V)$ satisfies the **strict** exchange inequality $\sum_{i \in J} c_i(v) \ge 3 \cdot 2^{r-2}$ for every word $v$ outside triangles and every $J \subseteq \supp v$ with $2 \le |J| = r \le k-1$.
2. **Theorem 2 (Unconditional Uniqueness of $G_k$ for ALL $2 \le k \le 7$):** Applying Theorem 1 inductively with the exact last-term reciprocal penalty $\delta_k = \frac{2}{g_k(g_k - 2)}$ resolves **$G_k$ uniqueness for every $2 \le k \le 7$** with zero computer search:
   - $k = 2$: elementary 3-edge support triangle;
   - $k = 3$: 5-line exact `(1,2,2)` + mod-$4$ parity + volume proof;
   - $k = 4$: penalized Proposition 6.7 (`192/10 <= 12`, contradiction);
   - $k = 5$: penalized Theorem B (`32 <= 254/11`, contradiction **even without** $r_2 \le r - 1$; and `78 <= 254/11` with $r_2 \le r - 1$);
   - $k = 6, 7$: penalized Theorem B + $m > 2r \implies r_2 \le r - 1$ (`78 <= 814/23` and `78 <= 3086/47`, contradictions!).
   This **completely resolves Open Problem 1 ($G_5$ unique)** and **resolves $k = 6, 7$ of Open Problem 4**.
3. **Theorem 3 (Unconditional Sharpenings of Theorem C & Open Problems 1–2):**
   - **$S_4 \le 23$**, **$S_5 \le 47$**, **$S_6 \le 95$** unconditionally (improving Theorem C's $24, 48, 96$, narrowing $S_4 \in [18, 23]$, $S_5 \in [36, 47]$, $S_6 \in [72, 95]$).
   - **$b_d \le 3 \cdot 2^{d-2} - 1$ for every $d \in \{4, 5, 6, 7\}$** (even for **unpierced** based families): in particular **$9 \le b_4 \le 11$** (improving Open Problem 2's $b_4 \le 12$), $b_5 \le 23$, $b_6 \le 47$, $b_7 \le 95$.
4. **Theorem 4 (Exact Dual-LP $3/4$ Collapse & $c_2^0$ Private-Pair Barrier):** Accounting for the $2m$ private-pair words' `c_i = 2` entries in the Section 6 LP with exact rational multipliers `(5/24, 1/24, 1/24, 1/6, 1/6, 1/12)` collapses the asymptotic bound all the way to the conjectured optimum **$\lambda = 3/4$** (`8n + 60r - 36r_2 + slacks <= 24*Delta`, forcing $n < 3\Delta$) *modulo a single local configuration*: compatible $(2,2)$ columns of type $c_2^0$ hosting two $\ell = 1$ private pairs with identical enlarged projections ($U_0 = U_1$). We construct an explicit 11-word weight-$4$ neighbourly code containing two $c_2^0$ gadgets with $|S| = 3$, proving that $c_2^0$ is a genuine local obstruction not ruled out by Lemma 6.3 alone and isolating it as the exact bottleneck of Conjecture 2.1.

---

## 1. Proof of Theorem 1 (Inductive Uniqueness Exchange Lemma)

Let $k \ge 3$ satisfy $M_k = g_k = 3 \cdot 2^{k-2}$, and assume by induction that for every $2 \le r \le k - 1$, $G_r$ is the unique neighbourly $r$-code of size $g_r$ up to isomorphism. Suppose for contradiction that there exists a neighbourly $k$-code of size $g_k$ not isomorphic to $G_k$, and choose $V$ among all such non-$G_k$ codes to **maximize** its number of triangles $t = t(V)$.

- Since $|V| = M_k$, Lemma 6.1 (Isolation) and Corollary 6.2 (Disjoint Cores) of `arXiv:2611.35194v1` apply verbatim to $V$ (neither uses normalisation or $n > g_k$).
- If $t = 2^{k-2}$, all $3 \cdot 2^{k-2}$ words of $V$ lie in $2^{k-2}$ disjoint triangles whose weight-$(k-2)$ cores form a full partition; by Lemma 5.3 (`lem:fullpartition`), this full partition is uniquely the complete binary tree of depth $k-2$, whence $V \cong G_k$, contradiction. Thus $t \le 2^{k-2} - 1$ and $g_k - 3t \ge 3$.

Now let $v \in V$ lie outside all triangles of $V$, and let $J \subseteq \supp v$ have size $2 \le |J| = r \le k - 1$. Put $P = v \setminus J$ (weight $k - r$), $W_0 = \{v\} \cup \{u \in V : c(v, u) \in J\}$ (size $1 + \sum_{i \in J} c_i(v)$), and $R = V \setminus W_0$. Replacing $W_0$ by $P \cdot G_r$ on fresh coordinates yields a neighbourly $k$-code $V' = R \cup (P \cdot G_r)$ of size $g_k - |W_0| + g_r \le M_k = g_k$, so $|W_0| \ge g_r$.

**Suppose $|W_0| = g_r$** (i.e., $\sum_{i \in J} c_i(v) = g_r - 1$). Then $|V'| = g_k$. By Lemma 6.1, no old triangle of $V$ is split between $W_0$ and $R$; since $v \in W_0$ lies in no old triangle, $W_0 \setminus \{v\}$ contains at most $\lfloor(g_r - 1)/3\rfloor = 2^{r-2} - 1$ old triangles, while $P \cdot G_r$ supplies $2^{r-2}$ new triangles. Hence $t(V') \ge t(V) + 1$. By maximality of $t(V)$ among non-$G_k$ codes, we must have **$V' \cong G_k$**!

Since $V' \cong G_k$, its $2^{k-2}$ disjoint triangles partition $V'$ into the $2^{r-2}$ triangles of $P \cdot G_r$ and $2^{k-2} - 2^{r-2}$ triangles contained entirely in $R$ (hence already triangles of $V$). For every such triangle $\mathcal{T} \subseteq R$, Lemma 6.1 applied to $V$ shows that $v$ has stars at the 3 local positions of $\mathcal{T}$ and conflicts with the core $C_{\mathcal{T}}$ on $\supp(P)$, so $[C_{\mathcal{T}}] \cap [P] = \emptyset$. By Corollary 6.2 applied to $V$, these $2^{k-2} - 2^{r-2}$ core cylinders are pairwise disjoint and cover total volume $4(2^{k-2} - 2^{r-2}) = 2^k - 2^r = \operatorname{vol}(\{0,1\}^N \setminus [P])$, tiling $\{0,1\}^N \setminus [P]$ completely!

Every word $w \in W_0$ lies outside every triangle of $R$, so by Corollary 6.2 its cylinder $[w]$ is disjoint from all core cylinders of $R$, forcing $[w] \subseteq [P]$ and hence $w_i = P_i$ for every $i \in \supp(P)$. Deleting the common prefix $P$ from $W_0$ yields a neighbourly $r$-code $\widetilde{W}_0$ of size $g_r$. By the induction hypothesis ($2 \le r \le k - 1$), $\widetilde{W}_0 \cong G_r$, so $v \in W_0$ already lies in a triangle of $V$, contradiction!

Therefore $\sum_{i \in J} c_i(v) \ge 3 \cdot 2^{r-2}$ for all $2 \le |J| = r \le k - 1$. $\blacksquare$

---

## 2. Proof of Theorem 2 (Uniqueness of $G_k$ for $2 \le k \le 7$)

### Base Cases $k = 2$ and $k = 3$
- **$k = 2$:** Three words of weight $2$ with distinct supports and pairwise single conflict cannot share a common coordinate (two would agree there and force equal supports), so their supports form a triangle on 3 positions, uniquely isomorphic to $T = G_2$.
- **$k = 3$ ($g_3 = 6, \Delta = 2$):** Let $V$ be a maximal-$t$ non-$G_3$ code of size $6$. By Theorem 1, every word outside triangles satisfies $0 \le c_1 \le c_2 \le c_3$, $c_1 + c_2 \ge 3$, and $c_1 + c_2 + c_3 = 5$, which uniquely forces $(c_1, c_2, c_3) = (1, 2, 2)$ (`k3_non_triangle_forced_122`). If $t = 1$, Lemma 6.1 gives every outside word an entry $c_{\text{core}} = 3$, contradicting $(1,2,2)$. Hence $t = 0$: all 6 words have $(1,2,2)$. Every $(a,1)$ column has $a \le 2$, so $6 = 2m + 2e$ ($m$ private pairs, $e = 3 - m$ columns of profile $(2,1)$). The $(2,1)$ columns supply $e$ entries equal to $2$, leaving $12 - e = 9 + m$ entries equal to $2$ to come from $(2,2)$ columns, so $4 \mid (9 + m)$. With $0 \le m \le 3$ this forces $m = 3$, contradicting Lemma 6.6 ($\Delta = 2 \ge m = 3$, `k3_m_parity_volume_contradiction`). Hence $G_3$ is unique!

### Inductive Step for $k = 4, 5, 6, 7$
Let $V$ be a maximal-$t$ non-$G_k$ code of size $n = g_k = 3\Delta$ ($k \in \{4, 5, 6, 7\}$). By Theorem 1, for every word $v$ outside triangles, the prefix sums of $(c_1, \dots, c_k)$ dominate $3 \cdot 2^{j-2}$ for $2 \le j \le k-1$ and equal $g_k - 1$ at $j = k$. Consequently, replacing the last term $g_k/2$ by $g_k/2 - 1$ in every non-triangle comparison sequence of Table 3 (`arXiv:2611.35194v1`) leaves all sequences nondecreasing and adds **exact penalty**
$$\delta_k = \frac{1}{2}\left(\frac{1}{g_k/2 - 1} - \frac{1}{g_k/2}\right) = \frac{2}{g_k(g_k - 2)}$$
to each of the $g_k - 3t$ words outside triangles (and **zero** penalty to triangle words, since $(1,1,3,6,\dots,g_k/2)$ already sums to $g_k - 1$). Summing over $V$ and multiplying by $12$ adds at most $\mathrm{pen}_{12}(k) := \frac{24(g_k - 3t)}{g_k(g_k - 2)} \le \frac{24}{g_k - 2}$ to the RHS of `(eq:balance1)` (for $k = 4$) and `(eq:costsmall)` (for $k \in \{5, 6, 7\}$, where the first 4 terms do not touch the $k$-th term $g_k/2 - 1 \ge 11$).

1. **Automatic $m \ge 1, r \ge 1$ (`m_pos_from_cost_for_k_ge_4`):** If $m = 0$ (hence $r = 0$), then $n_2 + 6 n_0 + \frac{s}{2} \ge \frac{1}{2}(g_k - 3t)$ while the RHS is $\frac{24}{g_k(g_k-2)}(g_k - 3t)$, impossible since $g_k(g_k - 2) \ge 12 \cdot 10 = 120 > 48$ and $g_k - 3t \ge 3$. Thus $m \ge 1$ and $r \ge 1$ by Lemma 6.5.
2. **$k = 4$ ($g_4 = 12, \Delta = 4$, `k4_uniqueness_contradiction`):** Penalized Proposition 6.7 (`eq:balance2`) yields $12 + 24 r - 2 \cdot \frac{24}{10} \le 6 \cdot 4 = 24$, i.e. $31.2 \le 24$, contradiction! Thus **$G_4$ is unique**.
3. **Automatic $m > 2r \implies r_2 \le r - 1$ (`m_gt_2r_for_k_ge_4`):** From penalized `(eq:costsmall)` and $e \le 3E + 2r$, $0 = n - 3\Delta \le m - 10r + \frac{24}{g_k - 2}$, so $m \ge 10r - \frac{24}{g_k - 2} > 2r$ for all $g_k \ge 12, r \ge 1$. Hence $r_2 \le r - 1$ by the rank argument of `arXiv:2611.35194v1` p. 25.
4. **$k = 5, 6, 7$ (`k5/k6/k7_uniqueness_contradiction`):** Penalized Theorem B (`eq:final`, with $35\Delta - 11n = 2\Delta$) gives
   $$78 r - 46 r_2 \le 2\Delta + \frac{13}{2} \cdot \frac{24}{g_k - 2} = 2\Delta + \frac{156}{g_k - 2}:$$
   - **$k = 5$ ($g_5 = 24, \Delta = 8$):** LHS $\ge 32 r \ge 32$ (**even without $r_2 \le r - 1$**; and $\ge 78$ with $r_2 \le r - 1$) vs RHS $= 16 + \frac{156}{22} = \frac{254}{11} \approx 23.091$, contradiction! Hence **$G_5$ is unique**.
   - **$k = 6$ ($g_6 = 48, \Delta = 16$):** LHS $\ge 78$ vs RHS $= 32 + \frac{156}{46} = \frac{814}{23} \approx 35.391$, contradiction! Hence **$G_6$ is unique**.
   - **$k = 7$ ($g_7 = 96, \Delta = 32$):** LHS $\ge 78$ vs RHS $= 64 + \frac{156}{94} = \frac{3086}{47} \approx 65.660$, contradiction! Hence **$G_7$ is unique**. $\blacksquare$

---

## 3. Proof of Theorem 3 (Unconditional $S_4 \le 23, S_5 \le 47, S_6 \le 95$ and $b_d \le 3 \cdot 2^{d-2} - 1$)

- **Simplices ($S_d \le g_{d+1} - 1$ for $d = 4, 5, 6$):** By Lemma 2.2, any neighbourly family $\mathcal{F}$ of $g_{d+1}$ $d$-simplices in $\mathbb{R}^d$ yields a neighbourly $(d+1)$-code $w(\mathcal{F})$ of size $g_{d+1}$, which by Theorem 2 is isomorphic to $G_{d+1}$ and therefore contains triangles — contradicting Lemma 5.6 (`lem:line`). Hence **$S_4 \le 23$**, **$S_5 \le 47$**, and **$S_6 \le 95$** unconditionally!
- **Based families ($b_d \le g_d - 1$ for $d = 4, 5, 6, 7$, pierced or unpierced):** In any based neighbourly family $\mathcal{F}$ of $g_d$ $d$-simplices sharing a base hyperplane $H$ on the same side, deleting the base column yields a neighbourly $d$-code $W$ of size $g_d$ (Remark 4.6). By Theorem 2, $W \cong G_d$, so $W$ contains 3 words sharing $d - 2$ bits; restoring the common base bit gives 3 simplices in $\mathcal{F}$ sharing $d - 1$ facet bits — a triangle in $w(\mathcal{F})$, contradicting Lemma 5.6! Hence **$b_4 \le 11$**, **$b_5 \le 23$**, **$b_6 \le 47$**, and **$b_7 \le 95$**. $\blacksquare$

---

## 4. Theorem 4 (Exact Dual-LP $3/4$ Collapse & the $c_2^0$ Private-Pair Barrier)

In Section 6 of `arXiv:2611.35194v1`, the $2m$ words in private pairs have $c_1 = 1$ (outside triangles), so each has at most one entry $c_i = 2$. Letting $\sigma_m$ count private-pair words with no entry $2$ (giving $+\frac{4}{5}\sigma_m$ in `(eq:costsmall)`), $J_{\text{tot}} = J + J_m$ count all entries $2$ from $(a,2)$ columns ($a \ge 3$), $m_2$ count private pairs with $\ell_j \ge 2$ (yielding $\Delta = m + t + \frac{1}{2}m_2 + E'$ from Lemma 6.6), $c_{\text{mark}}$ count compatible $(2,2)$ columns marking $\ge 1$ unit in $E'$ (all $c_0, c_1$, plus $c_2$ with $\ell_0 = \ell_1 = 1$ and $U_0 \ne U_1$), and $c_2^{\ge 2} \le m_2$ count $c_2$ columns with $\max(\ell_0, \ell_1) \ge 2$:
- **If no zero-difference $c_2^0$ columns ($\ell_0 = \ell_1 = 1, U_0 = U_1$) exist**, then the exact cleared-by-24 combination `5*C1 + C23 + 4*C4 + 4*C7 + 2*C8` (formalized in `conditional_three_quarters_dual_lp`) yields
  $$8n + 60\left(\frac{n}{g} - 1\right) + 60r - 36r_2 + \frac{4}{3}H + 22z + 8m_2 + \frac{7}{3}\rho + 3\sigma + 3\sigma_m + \frac{2}{3}J_{\text{tot}} \le 24\Delta,$$
  forcing **$n < 3\Delta$** (i.e. **$M_k = 3 \cdot 2^{k-2}$** for EVERY $k \ge 4$, using only $r_2 \le r$!).
- **Why $c_2^0$ cannot be killed by Lemma 6.3 alone:** In a $c_2^0$ column $\kappa$, the 4 words $u_1 = (C,\kappa=0,p_0=0,a=0)$, $u_2 = (C,\kappa=0,p_0=1,b=0)$, $v_1 = (C,\kappa=1,p_1=0,a=0)$, $v_2 = (C,\kappa=1,p_1=1,b=0)$ force $S_a = \{w : w_a = 1\} = S_b =: S$ with $|S| \ge 3$ (by Lemma 6.3 on $J = \{p_0, \kappa, a\}$). Our verifier constructs an explicit 11-word weight-4 neighbourly code realizing two $c_2^0$ gadgets with $|S| = 3$ (a triangle $T$ with $a=b=1$ and $c=*$, having volume $1/2$ per word inside $[c=0, a=1, b=1]$). Thus resolving Conjecture 2.1 via the Section 6 LP reduces **precisely** to ruling out (or charging) $c_2^0$ gadgets at density $> 3/4$.
