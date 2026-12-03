# From Nearly Triangle-Free to Nearly Bipartite in Edge-Chromatic Critical Graphs (`arXiv:2611.40142`)

- **Paper:** Xuli Qi & Chunhui Ge, *From Nearly Triangle-Free to Nearly Bipartite in Edge-Chromatic Critical Graphs* (`arXiv:2611.40142`, Hebei University of Science and Technology, `math.CO`, Nov 2026) — proves three degree criteria forcing $H = G - a$ (triangle-free) to be bipartite, and hence the $\Delta$-critical graph $G$ to be nearly bipartite and overfull.
- **Verification Status:** **ALL PASS** — Pure-stdlib zero-float exact graph & algebraic verifier (`OVERALL: ALL PASS`, `29 ms`, SHA-256 `c2874f111a968ddd7055edc76420982e1d96c6f1ce8ab2597d42ad0c832ba8ab`) + **20 / 20** zero-dependency constructive Lean 4.36.0 theorems (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `3` axiom-free `[]`).

---

## Two Strict Strengthenings, Exact Sharpness Witnesses & Threshold Census

### 1. NEW Strict Strengthening & Exact Sharpness of `Lemma 2.9` (Bipartite Extension Lemma) (`T1`–`T5`)
- **Condition (1) ($\delta(G) > z - 1$) is 100% Redundant (`T1`–`T3`):** In `Lemma 2.9` (`lines 226–240`), Conditions (2) ($\delta(G) + d_1 + d_2 > x + y + 2z$) and (3) ($2\delta(G) > \max\{x,y\} + z$) **ALONE** force $G$ to be bipartite! Proof: Step A (no $w \in Z$ has neighbors in both $X$ and $Y$) uses ONLY (2); thus $Z = Z_X \cup Z_Y$; Step B (both $Z_X$ and $Z_Y$ are independent) uses ONLY (3); hence $(X \cup Z_X, Y \cup (Z_Y \setminus Z_X))$ is a bipartition (and in fact $Z_X \cap Z_Y = \emptyset$ automatically since (3) implies $\delta(G) \ge 1$).
- **Exact Sharpness of BOTH Remaining Conditions via Explicit $C_5$-Blow-Ups (`T4`–`T5`):**
  - **`G_11 = C_5[2, 3, 3, 2, 1]`** (11 vertices, triangle-free, non-bipartite, $X=V_0\cup V_2, Y=V_1\cup V_3, Z=V_4$): $x=5, y=5, z=1$, $\delta = d_1 = d_2 = 4$; Conditions (1) (`4 > 0`) and (3) (`8 > 6`) strictly hold while Condition (2) hits **EXACT EQUALITY** (`12 = 12`).
  - **`G_13 = C_5[5, 3, 1, 1, 3]`** (13 vertices, triangle-free, non-bipartite, $X=V_0, Y=V_1\cup V_4, Z=V_2\cup V_3$): $x=5, y=6, z=2$, $\delta=4, d_1=d_2=6$; Conditions (1) (`4 > 1`) and (2) (`16 > 15`) strictly hold while Condition (3) hits **EXACT EQUALITY** (`8 = 8`).

### 2. NEW Strict Strengthening of `Theorem 1.2` (`T9`–`T11`)
In `Section 4` (`line 260`), the authors bound $\sum_{u \in N_H(b)} (\Delta - d_H(u)) \le (\Delta - 1) + d_G(a) \le 2\Delta - 1$. In fact, because $a \in N_G(b)$ already contributes $\Delta - d_G(a)$ to $\sum_{u \in N_G(b)}(\Delta - d_G(u)) \le \Delta - 1$, AND $b \in N_G(a) \setminus N_H(b)$ forces $|N_H(b) \cap N_G(a)| \le d_G(a) - 1$:
$$\sum_{u \in N_H(b)} (\Delta - d_H(u)) \le 2 d_G(a) - 2 \le \Delta - 1 + d_G(a),$$
while at $c \in N_G(b) \setminus \{a\}$ we still have $\le \Delta - 1 + d_G(a)$. Consequently, `Theorem 1.2` holds under the **strictly weaker condition**
$$\Delta - 1 + d_G(a) < h(h + 1)$$
(instead of $2\Delta - 1 < h(h + 1)$), giving a strictly smaller $h$ on `1,306` pairs $(\Delta, d_G(a))$ with $4 \le \Delta \le 60$.

### 3. Complete Formal Verification of `Theorems 1.1, 1.2, 1.4` & Sharp Non-Vacuousness Census (`T6`–`T8`, `T12`–`T20`)
- Verified `Remark 1` ($2\Delta - 1 \le n$, `T6`), `Theorem 1.1` exact rational-inequality chain including $\frac{1}{2-5p} \le \frac{1}{2} + 2p$ for $0 \le p \le \frac{3}{20}$ (`T7`–`T8`), `Theorem 1.4` ($\Delta \ge 2 d_G(a) - 1$, multi-fan, Kierstead path, Lemma 2.9 reduction, `T14`–`T17`), and `Lemma 2.8` overfullness (`T19`–`T20`).
- **Exact Non-Vacuousness Thresholds (`T13`, `T18`):** Combining `Remark 1` ($\Delta \le \lfloor(n+1)/2\rfloor$) with `Corollary 1.3` ($\Delta \ge \lceil 3n/7 \rceil + \lceil \sqrt{n} \rceil$) shows that **`Corollary 1.3` is completely vacuous for ALL $3 \le n \le 188$**, becoming non-vacuous for the first time at **`n = 189`** (`81 + 14 = 95 = (189+1)/2`)! By contrast, `Corollary 1.5` (via `Theorem 1.4`) becomes non-vacuous already at **`n = 21`** when $d_G(a) = 2$ (`9 + 2 = 11 = (21+1)/2`).

---

## Artifacts
- Verifier: [`src/verify_nearly_triangle_free_critical_graphs.py`](src/verify_nearly_triangle_free_critical_graphs.py)
- Certificate: [`certificates/nearly_triangle_free_critical_graphs_cert.json`](certificates/nearly_triangle_free_critical_graphs_cert.json)
- Lean 4.36.0 proof: [`lean/NearlyTriangleFreeCriticalGraphs.lean`](lean/NearlyTriangleFreeCriticalGraphs.lean)
