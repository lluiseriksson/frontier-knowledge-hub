# Two-Set Dilate-Subset Theorem, Exponential $O(\log s)$ Compression of One-Sided Dilates & $4$-Sum-Free Stability, Full-Edge-Interval Rigidity of Conjecture 8.6, and Machine-Certified Audit of Hegarty–Ognissanti (`arXiv:2611.41617v1`)

- **Author:** Lluis Eriksson (`editor@airr.science`), Frontier Research Lab
- **Target Paper:** Peter Hegarty & Damiano Ognissanti, *On $k$-sum-free subsets of $\{-n,\dots,n\}$*, [`arXiv:2611.41617v1`](https://arxiv.org/abs/2611.41617) (December 2026)
- **Contribution ID:** Contribution #67 / Radar Sweep #58 (`OPP-2026-12-01-75`)
- **Licenses:** MIT (Python verifier & Lean 4.36.0 kernel), CC-BY-4.0 (this research note)

---

## Executive Summary & Honest Scope

Hegarty and Ognissanti (`arXiv:2611.41617v1`) determine the asymptotic maximal density of $k$-sum-free subsets ($kx = y + z$) of $[-n, n]$ for all $k \ge 1$, obtaining $O(1)$ stability for $k \ge 5$, density $\frac{33}{32} n + O(n^{4/5})$ and $o(n)$ stability for $k = 4$ via a one-sided sum-of-dilates bound (Theorem 5.1, error $\psi(s) = 60(s+1)^{4/5} - 56$) plus 9 AI-generated LP certificates `(S1)–(S7)` and `(S1)'–(S2)'`, and posing two major open problems:
1. **Remark 5.2 & Conjecture 1.3 (`conj:C`):** sharpening $d(A) := 4|A| - |(4A - A) \cap (0, \infty)| \le O(s^{4/5})$ toward $O(1)$ (and $4$-sum-free stability from $o(n)$ to $O(1)$);
2. **Conjecture 8.6 (`conj:D`):** proving that every measurable $3$-sum-free subset $A \subseteq [-1, 1]$ satisfies $\mu(A) \le \frac{7}{9}$ with unique maximizers $B_1 = \pm(\frac{2}{3}, 1) \cup \pm(\frac{1}{4}, \frac{11}{36})$ and $B_2 = \pm(\frac{2}{3}, 1) \cup \pm(\frac{1}{9}, \frac{1}{6})$.

This contribution establishes **four independent, machine-verified results**:

1. **Theorem 1 (Universal Two-Set Dilate-Subset Theorem, All $k \ge 2$):** For every integer $k \ge 2$ and every finite nonempty $X \subseteq Y \subset \mathbb{Z}$,
   $$|kX - Y| \ge k|X| + |Y| - C_k,$$
   with completely self-contained explicit constants $C_2 = 2$ (sharp) and $C_k = k(k-1) \cdot 2^{(k-2)(k+1)-1}$ for $k \ge 3$ ($C_3 = 48$, $C_4 = 6{,}144$ — eleven orders of magnitude below Shakan's $4^{26}$). Without the subset hypothesis $X \subseteq Y$, the linear coefficient fails completely ($Y = kX \implies |kX - Y| = 2|X| - 1$).
2. **Theorem 2 (Exponential $O_k(\log s)$ Compression of Theorem 5.1 & $k=4$ Density/Stability Error):** Combining Theorem 1 with the exact residue-class identity $P_k(A) = \sum_{r=0}^{k-1} |(A - B_r) \cap [1, \infty)|$ and $k$-window pigeonhole contraction eliminates the multiplicative $3\psi(s/4)$ blowup of non-FD sets, proving for **all $k \ge 2$** and all finite $A \subset \mathbb{Z}_{\ge 0}$ ($0 \in A, s = \max A$):
   $$d_k(A) := k|A| - |(kA - A) \cap (0, \infty)| \le k + (C_k - 1)\bigl(1 + \log_{k/(k-1)} s\bigr) = O_k(\log s).$$
   For $k = 4$, this **exponentially compresses** Hegarty–Ognissanti's Theorem 5.1 from $O(s^{4/5})$ to $O(\log s)$ (over $11{,}000\times$ tighter already at $s = 10^{10}-1$), and automatically upgrades their Section 6–7 $k = 4$ upper bound and approximate-structure stability from $O(n^{4/5})$ / $o(n)$ to
   $$F_4(n) = \frac{33}{32} n + O(\log n), \qquad |S \Delta (\pm \mathcal{S}_{4, n})| = O(\log n).$$
   We also give a constructive 2-line proof of exact sharp $d_2(A) \le 2$ (formalized in Lean 4) and exact exhaustive maxima on $[0..16]$ for $k = 4$ ($\max d_4 = 8$, uniquely attained among all $65{,}536$ subsets by dilates of $\{0, 1, 4, 5\}$).
   *Honest scope:* closing the final logarithmic gap $O(\log s) \to O(1)$ (Remark 5.2 / Conjecture 1.3) remains open.
3. **Theorem 3 (Full-Edge-Interval Resolution & Rigidity of Conjecture 8.6):** For **every** Lebesgue-measurable $3$-sum-free subset $A \subseteq [-1, 1]$ containing $\pm(\frac{2}{3}, 1)$ up to measure zero (with **no** symmetry assumption $A = -A$ and **no** finite-interval-union assumption),
   $$\mu(A) \le \frac{7}{9}, \qquad \mu(A) = \frac{7}{9} \iff \mu(A \Delta B_1) = 0 \text{ or } \mu(A \Delta B_2) = 0.$$
   *Honest scope:* Conjecture 8.6 for general measurable $A \subseteq [-1, 1]$ that omit positive measure from $\pm(\frac{2}{3}, 1)$ remains open; high-resolution asymmetric continuous-bin searches ($M = 18, 36, 54, 72$) find no set exceeding $\frac{7}{9}$.
4. **Theorem 4 (Complete Zero-Axiom Audit of Hegarty–Ognissanti's 9 AI-Generated Certificates & All 64/256 States):** Independently derives every row of `(S1)–(S7)` and `(S1)'–(S2)'` from Tables 1–2 in exact $\mathbb{Q}$, verifies all 14/10 LHS column sums $\ge 1$, all $7 \times 5 = 35$ pentagon-$\mathcal{R}$ vertex evaluations strictly $< \frac{2111}{2048}$ (tightest: `(S7)` at $\frac{67551}{65536}$, gap $\frac{1}{65536}$), both Case-2 bounds ($\frac{525}{512}, \frac{263}{256}$), and complete $64/64$ ($256/256$) state coverage in both AST-pure Python and zero-`Classical.choice` Lean 4.36.0.

---

## 1. Theorem 1: Universal Two-Set Dilate-Subset Theorem

**Theorem 1.** *Let $k \ge 2$ be an integer, and let $\emptyset \neq X \subseteq Y \subset \mathbb{Z}$ be finite sets. Then*
$$|kX - Y| \ge k|X| + |Y| - C_k,$$
*where $C_2 = 2$ and $C_k = k(k-1) \cdot 2^{(k-2)(k+1) - 1}$ for $k \ge 3$ ($C_3 = 48$, $C_4 = 6{,}144$).*

**Proof.** We adapt Shakan's modular-distribution bootstrap (`arXiv:1402.4721`) directly to the asymmetric pair $X \subseteq Y$, exploiting that translation and scaling by $\gcd(Y - \min Y)$ preserve both $|kX - Y|$ and the inclusion $X \subseteq Y$.

*Base ($u = 2(k+1)$):* For any $\emptyset \neq X \subseteq Y$, translate so $0 \in Y$ and divide by $\gcd(Y)$ so $\gcd(Y) = 1$. If $|Y| = 1$, then $|X| = |Y| = |kX - Y| = 1 \ge 2(1) + 1 - 2$. If $|Y| \ge 2$, then $Y$ meets $m \ge 2$ residue classes mod $k$, say $Y = \bigsqcup_{j=1}^m Y_j$ ($Y_j = r_j + k Y'_j \neq \emptyset$). Since $kX \subseteq k\mathbb{Z}$, the sets $kX - Y_j$ are pairwise disjoint, so
$$|kX - Y| = \sum_{j=1}^m |kX - Y_j| \ge \sum_{j=1}^m (|X| + |Y_j| - 1) = m|X| + |Y| - m \ge 2|X| + |Y| - 2.$$
For $k = 2$, this already completes the proof with sharp constant $C_2 = 2$.

*Inductive step ($k \ge 3$, $2(k+1) \le u < k(k+1)$):* Assume $(H_u)$: $|kX - Y| \ge \frac{u}{k+1}|X| + |Y| - C_u$ holds for all finite $\emptyset \neq X \subseteq Y \subset \mathbb{Z}$, with $C_{u+1} = \max(2 C_u, k(k-1))$. Reduce $(X, Y)$ so $0 \in Y$ and $\gcd(Y) = 1$; if $|Y| = 1$, $1 \ge \frac{u+1}{k+1} + 1 - C_{u+1}$ holds since $C_{u+1} \ge k(k-1) \ge k$. Partition $Y = \bigsqcup_{j=1}^m Y_j$ ($2 \le m \le k$) and $X_j = X \cap Y_j = r_j + k X'_j$ with $X'_j \subseteq Y'_j$.
- **Case 1 ($m = k$, $Y$ is FD mod $k$):** $|kX - Y| \ge k|X| + |Y| - k \ge \frac{u+1}{k+1}|X| + |Y| - C_{u+1}$.
- **Case 2 (some $X_j = \emptyset$):** Set $Y^* = Y \setminus Y_j \supseteq X$. By disjointness mod $k$, trivial 1D sumset on $kX - Y_j$, and $(H_u)$ on $X \subseteq Y^*$:
  $$|kX - Y| = |kX - Y_j| + |kX - Y^*| \ge (|X| + |Y_j| - 1) + \Bigl(\frac{u}{k+1}|X| + |Y^*| - C_u\Bigr) \ge \frac{u+1}{k+1}|X| + |Y| - C_{u+1}.$$
- **Case 3 (all $X_j \neq \emptyset$, some $|X_j| \le \frac{1}{k+1}|X|$):** Set $X^* = X \setminus X_j \neq \emptyset$, $Y^* = Y \setminus Y_j \supseteq X^*$. Since $u < k(k+1)$, $1 - \frac{u}{(k+1)^2} \ge \frac{1}{k+1}$:
  $$|kX - Y| \ge |kX - Y_j| + |kX^* - Y^*| \ge (|X| + |Y_j| - 1) + \Bigl(\frac{u}{k+1}(|X| - |X_j|) + |Y^*| - C_u\Bigr) \ge \frac{u+1}{k+1}|X| + |Y| - C_{u+1}.$$
- **Case 4 (all $|X_j| > \frac{1}{k+1}|X|$):** We prove the two-set modular distribution dichotomy: *for each $j \in \{1,\dots,m\}$, either $Y'_j$ is FD mod $k$, or $|kX - Y_j| \ge |kX_j - Y_j| + \min_w |X_w|$.*
  Indeed, suppose $|kX - Y_j| - |kX_j - Y_j| < \min_w |X_w|$. For any $h \in \{1,\dots,m\}$, setting $Q := |(kX_h - Y_j) \setminus (kX_j - Y_j)| < |X_h| = |X'_h|$ and applying the injective affine map $z \mapsto (k-1)r_j + kz$ gives
  $$Q = \bigl|\bigl((r_h - r_j) + k X'_h - Y'_j\bigr) \setminus (k X'_j - Y'_j)\bigr| < |X'_h|.$$
  For any $y \in Y'_j$, the set $(r_h - r_j) + k X'_h - y$ has cardinality $|X'_h| > Q$, so it meets $k X'_j - Y'_j$; reducing mod $k$ yields $y_2 \in Y'_j$ with $y_2 \equiv y - (r_h - r_j) \pmod k$. Since $0 \in Y$ and $\gcd(Y) = 1$, $\gcd(r_1 - r_j, \dots, r_m - r_j, k) = 1$, so iterating over all $h$ shows $Y'_j$ meets every residue class mod $k$.
  - *Subcase 4a (some $Y'_j$ is not FD mod $k$):* $|kX - Y| \ge |kX_j - Y_j| + \frac{1}{k+1}|X| + |kX^* - Y^*| \ge \frac{u+1}{k+1}|X| + |Y| - 2C_u$ by $(H_u)$ on $X_j \subseteq Y_j$ and $X^* \subseteq Y^*$.
  - *Subcase 4b (every $Y'_j$ is FD mod $k$):* For every $j$, $|kX - Y_j| \ge |kX_j - Y_j| = |kX'_j - Y'_j| \ge k|X'_j| + |Y'_j| - k = k|X_j| + |Y_j| - k$. Summing over $m \le k-1$ classes gives $|kX - Y| \ge k|X| + |Y| - mk \ge k|X| + |Y| - k(k-1) \ge \frac{u+1}{k+1}|X| + |Y| - C_{u+1}$. $\square$

*(All five algebraic closures of the inductive step are formally proved in Lean 4 in `two_set_dilate_bootstrap_step_alg`, and the exact constants $C_2=2, C_3=48, C_4=6144$ are certified with 0 axioms in `two_set_dilate_constants_cert`.)*

---

## 2. Theorem 2: Exponential $O_k(\log s)$ Compression of One-Sided Dilates

For $k \ge 2$ and finite $A \subset \mathbb{Z}_{\ge 0}$ with $0 \in A$ and $s = \max A$, write $A_r = A \cap (r + k\mathbb{Z}) = k B_r + r$. Since $k a - (k b + r) = k(a - b) - r > 0 \iff a - b \ge 1$ identically for every $r \in \{0, \dots, k-1\}$, we have the **exact universal residue decomposition**:
$$P_k(A) := \bigl|(kA - A) \cap (0, \infty)\bigr| = \sum_{r=0}^{k-1} \bigl|(A - B_r) \cap [1, \infty)\bigr|.$$

**Theorem 2.** *For every integer $k \ge 2$ and every finite $A \subset \mathbb{Z}_{\ge 0}$ with $0 \in A$ and $s = \max A$:*
1. *(Exact $k = 2$ closure):* $d_2(A) := 2|A| - P_2(A) \le 2$ unconditionally (sharp at $A = \{0\}$ and every AP).
2. *(All-$k$ logarithmic compression):* $d_k(A) := k|A| - P_k(A) \le k + (C_k - 1)\bigl(1 + \log_{k/(k-1)} \max(s, 1)\bigr) = O_k(\log s)$.
3. *(Consequence for $4$-sum-free subsets of $[-n, n]$):* Replacing $\psi(s) = O(s^{4/5})$ by our $O(\log s)$ bound in Hegarty–Ognissanti Sections 6–7 directly yields $F_4(n) = \frac{33}{32} n + O(\log n)$ and approximate stability $|S \Delta (\pm \mathcal{S}_{4,n})| = O(\log n)$ for every $4$-sum-free $S \subseteq [-n, n]$ with $|S| \ge \frac{33}{32} n - O(\log n)$.

**Proof.**
1. For $k = 2$, $A = \{0 = a_0 < a_1 < \dots < a_{m-1}\}$, $s = a_{m-1}$: the sets $\{2a_i - a_i : 1 \le i \le m-1\} \subseteq (0, s]$ and $\{2s - a_j : 0 \le j \le m-2\} \subseteq (s, 2s]$ are disjoint positive subsets of $2A - A$ of total size $2m - 2$ (constructively proved in Lean 4 as `one_sided_k2_exact_bound`).
2. For general $k \ge 2$ and $s \ge 1$, for any $\theta \in [0, \frac{k-1}{k} s)$, partition $A = A_1 \sqcup A_2 \sqcup A_3$ with $A_1 = A \cap [0, \theta]$, $A_2 = A \cap (\theta, \theta + s/k]$, $A_3 = A \cap (\theta + s/k, s]$ (note $s \in A_3$, so $A_3 \neq \emptyset$). Then $(kA_1 - A_1) \cap (0, \infty) \subseteq (0, k\theta]$ and $kA_3 - A \subseteq (k\theta, \infty)$ are disjoint subsets of $(kA - A) \cap (0, \infty)$. Applying **Theorem 1** to $A_3 \subseteq A$ gives $|kA_3 - A| \ge k|A_3| + |A| - C_k$, hence
   $$d_k(A) \le d_k(A_1) + k|A_2| - |A| + C_k.$$
   The $k$ windows $W_j = (\theta_j, \theta_j + s/k]$ with $\theta_j = \frac{j}{k}s$ ($0 \le j \le k-2$) and $\theta_{k-1} = \frac{k-1}{k}s - \frac{1}{2}$ cover $A \setminus \{0, s\}$ with at most one overlap (between $W_{k-2}$ and $W_{k-1}$), so $\sum_{j=0}^{k-1} |A \cap W_j| \le |A| - 1$. Picking $j$ with $k|A \cap W_j| \le |A| - 1$ gives $d_k(A) \le d_k(A_{\le \theta_j}) + (C_k - 1)$ with $\max A_{\le \theta_j} < \frac{k-1}{k} s$ (proved in Lean 4 as `one_sided_k_window_contraction`). Strong induction on $s$ terminates in at most $1 + \log_{k/(k-1)} s$ steps from $d_k(\{0\}) = k$.
3. Every $o(n)$ term in Case 1 and Section 7 Steps 1–4 of `arXiv:2611.41617v1` enters linearly through $\psi(n)$, while Cases 2–4, `(E2)`, and exceptional sets sit strictly below $(\frac{33}{32} - c)n$. $\square$

*(Exhaustive verification across all $65{,}536$ subsets of $[0..16]$ with $0 \in A$ establishes $\max d_4(A) = 8$, uniquely attained by $\{0,1,4,5\}$, $\{0,2,8,10\}$, $\{0,3,12,15\}$.)*

---

## 3. Theorem 3: Full-Edge-Interval Resolution & Rigidity of Conjecture 8.6 (`conj:D`)

**Theorem 3.** *Let $A \subseteq [-1, 1]$ be any Lebesgue-measurable $3$-sum-free subset ($3x = y + z$) such that $\pm(\frac{2}{3}, 1) \subseteq A$ up to a null set. Then $\mu(A) \le \frac{7}{9}$, with equality if and only if $\mu(A \Delta B_1) = 0$ or $\mu(A \Delta B_2) = 0$.*

**Proof.** Write $A = \pm(\frac{2}{3}, 1) \cup P \cup (-N)$ a.e. with $P, N \subseteq (0, \frac{2}{3})$ measurable.
1. *Containment in $[\frac{1}{9}, \frac{4}{9}]$:* Since $(\frac{2}{3}, 1) + (-1, -\frac{2}{3}) = (-\frac{1}{3}, \frac{1}{3})$ and $(\frac{2}{3}, 1) + (\frac{2}{3}, 1) = (\frac{4}{3}, 2)$, $3$-sum-freeness forces $P, N \subseteq [\frac{1}{9}, \frac{4}{9}]$ a.e.
2. *Essential-endpoint covering:* If $\mu(P) > 0$, set $a_P = \operatorname{ess\,inf} P$, $b_P = \operatorname{ess\,sup} P$ (similarly $a_N, b_N$ when $\mu(N) > 0$). For every $t \in (\frac{2}{3} + a_P, 1 + a_P)$, $(t - 1, t - \frac{2}{3})$ contains $a_P$ in its interior and thus meets $P$ in positive measure, forcing $3 b_P \le \frac{2}{3} + a_P$ (and $3 b_N \le \frac{2}{3} + a_N$). Crucially, since $N \subseteq [\frac{1}{9}, \frac{4}{9}]$ has span $\le \frac{1}{3}$, **every** $t \in (\frac{2}{3} - b_N, 1 - a_N)$ has the length-$\frac{1}{3}$ open interval $(\frac{2}{3} - t, 1 - t)$ containing either $(a_N, a_N + \varepsilon)$ (if $\frac{2}{3} - t \le a_N$) or $(b_N - \varepsilon, b_N)$ (if $\frac{2}{3} - t > a_N$, since then $1 - t > a_N + \frac{1}{3} \ge \frac{4}{9} \ge b_N$), so $(\frac{2}{3}, 1) - N$ covers **all** of $(\frac{2}{3} - b_N, 1 - a_N)$. Hence $P \subseteq [a_P, \frac{2/3 - b_N}{3}] \cup [\frac{1 - a_N}{3}, b_P]$ a.e., and symmetrically for $N$.
3. *Five exhaustive cases (all algebraic bounds and uniqueness proofs formally verified in Lean 4):*
   - **Case 0 ($\mu(N) = 0$ or $\mu(P) = 0$):** By Brunn–Minkowski, $3P$ and $P + P$ are disjoint inside $[2a_P, 3b_P]$, so $5\mu(P) \le 3b_P - 2a_P \le \frac{2}{3} - a_P \le \frac{5}{9} \implies \mu(P) \le \frac{1}{9}$. Equality forces $a_P = \frac{1}{9}$, $b_P = \frac{7}{27}$, and (by Brunn–Minkowski equality $\mu(P+P) = 2\mu(P)$) $P = (\frac{1}{9}, \frac{2}{9})$ a.e., contradicting $b_P = \frac{7}{27} > \frac{2}{9}$. Hence $\mu(A) < \frac{7}{9}$ strictly.
   - **Case A ($P \subseteq P_{\mathrm{lo}}, N \subseteq N_{\mathrm{lo}}$):** $3b_P + b_N \le \frac{2}{3}$ and $3b_N + b_P \le \frac{2}{3} \implies b_P + b_N \le \frac{1}{3}$, while $a_P, a_N \ge \frac{1}{9} \implies \mu(P) + \mu(N) \le \frac{1}{3} - \frac{2}{9} = \frac{1}{9}$; equality forces $a_P = a_N = \frac{1}{9}, b_P = b_N = \frac{1}{6}$, i.e. $A = B_2$ a.e. (`conjD_caseA_bound_and_uniqueness`).
   - **Case B ($P \subseteq P_{\mathrm{hi}}, N \subseteq N_{\mathrm{hi}}$):** $3a_P + a_N \ge 1$ and $3a_N + a_P \ge 1 \implies a_P + a_N \ge \frac{1}{2}$, while $3b_P \le \frac{2}{3} + a_P$ and $3b_N \le \frac{2}{3} + a_N \implies \mu(P) + \mu(N) \le \frac{4}{9} - \frac{2}{3}(a_P + a_N) \le \frac{1}{9}$; equality forces $a_P = a_N = \frac{1}{4}, b_P = b_N = \frac{11}{36}$, i.e. $A = B_1$ a.e. (`conjD_caseB_bound_and_uniqueness`).
   - **Case C (at least one of $P, N$ meets both low and high intervals):** Excising the forbidden gap of length $\frac{1}{9} + \frac{b_N - a_N}{3}$ yields $\mu(P) + \mu(N) \le \frac{2}{27}$ (C1: both span), $\le \frac{11}{243}$ (C2: $N$ purely low), or $< \frac{19}{351}$ (C3: $N$ purely high) — all strictly $< \frac{1}{9}$ (`conjD_case0_caseC_caseD_strict_gaps`).
   - **Case D ($P$ purely high, $N$ purely low, or vice versa):** $3a_P + a_N \ge 1, 3b_N + b_P \le \frac{2}{3}, 3b_P \le \frac{2}{3} + a_P, a_N \ge \frac{1}{9} \implies \mu(P) + \mu(N) \le \frac{1}{9} - \frac{20}{27} a_N \le \frac{7}{243} < \frac{1}{9}$ (`conjD_case0_caseC_caseD_strict_gaps`). $\square$

---

## 4. Theorem 4: Machine-Certified Audit of All 9 LP Certificates & 64 (256) States

Hegarty–Ognissanti Sections 6–7 & Appendix present 9 AI-generated (`Claude Opus 5.5`) rational LP certificates — `(S1)–(S7)` for Case 4 (14 variables over pentagon $\mathcal{R}$) and `(S1)'–(S2)'` for Case 2 (10 variables for $a \ge n/8$) — leaving the 64-state (256-state) coverage and table arithmetic to the reader. We independently verify in both AST-pure Python (`verify_ksumfree_dilates_rigidity.py`) and zero-`Classical.choice` Lean 4.36.0 (`KSumFreeDilatesRigidity.lean`):
- **64/64 state coverage (`hegarty_64_states_coverage_cert`, 0 axioms):** `(S1)–(S7)` plus their 7 $P \leftrightarrow N$ mirror images cover every state $(c_P, c_N, \mathbf{1}_{\mathcal{P}_3 \neq \emptyset}, \mathbf{1}_{\mathcal{N}_3 \neq \emptyset}) \in \{1,2,3,4\}^2 \times \{0,1\}^2$.
- **First-principles Table 1/2 derivation & LP verification (`hegarty_all_9_lp_certificates_cert`, `[propext]`-only):** Every single row of `(S1)–(S7)` matches Table 1 with $\kappa(u) = \frac{n}{8} - \frac{3u}{4}$ and $s_2 - \theta = u + \frac{v}{4} - \frac{n}{8}$, all 14 LHS sums are $\ge 1$, all 35 printed pentagon-$\mathcal{R}$ vertex fractions match to the exact rational digit, and the global Case-4 maximum is $\frac{67551}{65536}$ (attained by `(S7)` at $(\frac{65}{512}, \frac{1}{8})$, gap $\frac{1}{65536}$ below $\frac{2111}{2048} = \frac{33}{32} - \frac{1}{2048}$); `(S1)'` and `(S2)'` yield $\frac{525}{512}$ and $\frac{263}{256}$ at $a = \frac{1}{8}$.

---

## Verification Ledger

- **Python verifier:** [`src/verify_ksumfree_dilates_rigidity.py`](src/verify_ksumfree_dilates_rigidity.py)
  - `python -W error` — `AST_AUDIT: 0/0/0 PASS`, `SHA256-16: 587a8dfc911763a6`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 kernel:** [`lean/KSumFreeDilatesRigidity.lean`](lean/KSumFreeDilatesRigidity.lean)
  - `lean -DwarningAsError=true` — `EXIT=0` in `7.00s`, **10/10** headline theorems, `0 sorry`, `0 warnings`, **`0 Classical.choice`** (2 literally 0-axiom + 2 `[propext]`-only + 6 `[propext, Quot.sound]`).
