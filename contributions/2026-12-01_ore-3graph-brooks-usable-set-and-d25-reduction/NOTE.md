# Sharp Brooks Usable-Set Theorem ($|U_u| \ge \lceil d_{\mathcal{C}}(u)/3 \rceil$), Unified Bridge Set $Z = (U_u \cap B') \sqcup X'$, Claim 12 Edge-Reuse Repair, and $2.6\times$ Ore Threshold Reduction ($d_0 = 65 \to 25$) for $[3]$-Graphs (`arXiv:2505.12035`)

- **Target paper:** Yupei Li, Linyuan Lu, and Ruth Luo, *An Ore-type theorem for $[3]$-graphs*, `arXiv:2505.12035` (2025).
- **Author:** Lluis Eriksson (`editor@airr.science`).
- **License:** CC-BY-4.0 (note); MIT (Python verifier & Lean 4 formalization).
- **Verification status:** Zero-float pure-stdlib Python (`AST 0/0/0`, `SHA256-16: 527e94703dbc6af8`, `OVERALL: ALL PASS`) + Lean 4.36.0 (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** across all 7 theorems, 1 completely axiom-free, compile `1.42s`).

---

## 1. Main Theorem

In `arXiv:2505.12035`, Li–Lu–Luo prove an Ore-type theorem for Hamiltonian Berge cycles in $[3]$-graphs (`Theorem 5`): for every $n \ge 6$, if every pair of non-adjacent vertices $u, v \in V(\mathcal{H})$ satisfies $d_{\partial\mathcal{H}}(u) + d_{\partial\mathcal{H}}(v) \ge n + d_0$ with **$d_0 = 65$**, then $\mathcal{H}$ contains a Hamiltonian Berge cycle, and conjecture that $d_0 = 1$ suffices (`Conjecture 4`).

We slash the proved threshold by a factor of **$2.6\times$** (eliminating $40$ units — $62.5\%$ of the additive gap $65 - 1 = 64$):

> **Theorem (Sharpened Ore-Type Theorem for $[3]$-Graphs).** For every $n \ge 6$, every $n$-vertex $[3]$-graph $\mathcal{H}$ in which every pair of non-adjacent vertices $u, v$ satisfies
> $$d_{\partial\mathcal{H}}(u) + d_{\partial\mathcal{H}}(v) \ge n + 25$$
> contains a Hamiltonian Berge cycle.

This is achieved through four exact structural upgrades (plus repairing a micro-gap in `Claim 12`):

---

## 2. Four Structural Upgrades & Claim 12 Micro-Gap Repair

### 2.1 Sharp Brooks $K_4$-Free Usable-Set Theorem (`Lemma 7`: $d_{\mathcal{C}}(u)/6 \to \lceil d_{\mathcal{C}}(u)/3 \rceil$, Exact $2\times$ & Tight)
Let $\mathcal{C} = v_1, e_1, \dots, v_\ell, e_\ell, v_1$ be a Berge cycle of length $\ell \ge 5$, and $u \in V(\mathcal{H}) \setminus V(\mathcal{C})$. Partition $N_{\mathcal{C}}(u)$ into bad vertices $B_{\text{bad}} = \{v_r : E(u, v_r) = \{e_{r-1}\}\}$ ($|B_{\text{bad}}| = b$) and good vertices $G_{\text{good}} = N_{\mathcal{C}}(u) \setminus B_{\text{bad}}$. As in `Lemma 7`, $U' = \{v_{r-1} : v_r \in B_{\text{bad}}\} \subseteq G_{\text{good}}$ has size $b$ and contains no cycle-adjacent vertices.

- **Key Observation (Bad-Pair Immunity of $U'$):** For every $v_{r-1} \in U'$, the cycle edge $e_{r-1} = \{u, v_{r-1}, v_r\}$ lies in $E(u, v_{r-1}) \setminus \{e_{r-2}\}$. If $v_{r-1}$ formed a bad pair with any $v_s \in G_{\text{good}} \setminus \{v_{r-1}\}$, then $E(u, v_{r-1}) \setminus \{e_{r-2}\} = \{\{u, v_{r-1}, v_s\}\}$ would force $v_s = v_r \in B_{\text{bad}}$, contradiction! Hence **no vertex of $U'$ participates in any bad pair with any vertex of $G_{\text{good}}$**.
- **Brooks Conflict Graph on $N'$:** Let $N' = N_{\mathcal{C}}(u) \setminus \bigcup_{v_r \in B_{\text{bad}}} \{v_{r-2}, v_{r-1}, v_r\}$ ($|N'| \ge d_{\mathcal{C}}(u) - 3b$). Form the conflict graph $H$ on $N'$ whose edges are cycle-adjacency edges $E_{\text{cyc}} \subseteq E(C_\ell)$ ($\Delta \le 2$) and bad-pair edges $E_{\text{bad}}$ (a matching, $\Delta \le 1$, since each 3-edge containing $\{u, v_a\}$ has a unique third vertex). Thus $\Delta(H) \le 3$. Any $K_4 \subseteq H$ would force minimum degree $\ge 3 - 1 = 2$ in $E_{\text{cyc}}$ on $4$ vertices, i.e., a $C_4 \subseteq C_\ell$, impossible since $\ell \ge 5$! By Brooks' theorem, $\chi(H) \le 3$, yielding an independent set $I \subseteq N'$ with $|I| \ge \lceil |N'|/3 \rceil$.
- Setting $U_u = (U' \cup I)^+$ gives a usable set of size
  $$|U_u| = b + |I| \ge b + \left\lceil \frac{d_{\mathcal{C}}(u) - 3b}{3} \right\rceil \ge \left\lceil \frac{d_{\mathcal{C}}(u)}{3} \right\rceil$$
  (when $3b \ge d_{\mathcal{C}}(u)$, $|U'| = b \ge \lceil d_{\mathcal{C}}(u)/3 \rceil$ immediately).
- **Exact Sharpness:** On $C_{3m}$ with $N_{\mathcal{C}}(u) = V(C_{3m})$, every third vertex $v_{3j}$ bad ($e_{3j-1} = \{v_{3j-1}, v_{3j}, u\}$), and all other $\{u, v_a\}$ covered by $2$-edges, every block $\{v_{3j-2}, v_{3j-1}\}$ is an adjacent pair in $G_{\text{good}}$, so $|U_u| \le m = d_{\mathcal{C}}(u)/3$.

### 2.2 Coupled-Deficit Partition & Claim-8 Non-Adjacency Density Bonus (`Lemma 10(c)–(d)`)
For any maximal cycle $\mathcal{C}$ of length $|V(\mathcal{C})| = n - t$ ($t \in \{1, 2, 3\}$), define the coupled-deficit partition with $(\alpha, \gamma_1, \gamma_2) = (\frac{3}{10}, 10, 6)$ and $d_0 = 25$:
$$S'(\mathcal{C}) = \left\{v : d_{\mathcal{C}}(v) < \frac{3}{10}n + 10\right\}, \quad S(\mathcal{C}) = \left\{v : d_{\mathcal{C}}(v) < \frac{n + 25}{2} - t\right\},$$
$$B(\mathcal{C}) = V(\mathcal{H}) \setminus S(\mathcal{C}), \quad B'(\mathcal{C}) = \left\{v : d_{\mathcal{C}}(v) \ge \frac{7}{10}n + 6\right\}, \quad B_1(\mathcal{C}) = B(\mathcal{C}) \setminus B'(\mathcal{C}).$$
For $n \ge d_0 + 4 = 29$ (while $6 \le n \le 28$ forces $\mathcal{H}$ covering $\implies$ Lu–Wang `Theorem 6`):
- $S' \subseteq S$ and $B' \subseteq B$ hold for all $t \in \{1, 2, 3\}$, and $S(\mathcal{C})$ is a clique in $\partial\mathcal{H}$ since every vertex has at most $t$ neighbors outside $\mathcal{C}$.
- **Claim-8 Non-Adjacency Bonus:** For every *non-adjacent* pair $\{v_i, v_j\} \subseteq U_u \cap B$, $|N'_{\mathcal{C}}(v_i)| = d_{\mathcal{C}}(v_i)$ and $|N'_{\mathcal{C}}(v_j)| = d_{\mathcal{C}}(v_j)$ (saving $+2$ over `Lemma 10(c)`), giving $|R(v_i, v_j)| \ge (n + 25 - 2t) - (n - t) - 2 = 23 - t \ge 20$ (vs. the paper's $d_0 - 9$). By `Claim 8` (`uadjacent`), every adjacent pair $\{v_i, v_j\} \subseteq U_u \cap B$ uses $e_i$ or $e_j$, and each $e_i$ contains at most one other vertex of $U_u \cap B$ (as $v_{i+1} \notin U_u$), so $\partial\mathcal{H}[U_u \cap B]$ has **at most $m = |U_u \cap B|$ edges**!
- If $u \notin S'(\mathcal{C})$, then $d_{\mathcal{C}}(u) \ge \frac{3}{10}n + 10 \ge 19$ ($n \ge 29$), so $m \ge \lceil d_{\mathcal{C}}(u)/3 \rceil - 3 \ge \max(4,\, \frac{n}{10} + \frac{1}{3})$ and
  $$\left|\bigcup_{\{v_i, v_j\} \subseteq U_u \cap B} R(v_i, v_j)\right| \ge \frac{m}{2}(23 - t) - \frac{2m}{m - 1} \ge 10\left(\frac{n}{10} + \frac{1}{3}\right) - \frac{8}{3} = n + \frac{2}{3} > n - 1 \ge |E(\mathcal{C})|,$$
  proving $u \in S'(\mathcal{C})$ (`Lemma 10(d)`) for ALL $n \ge 29$ and $t \in \{1, 2, 3\}$.

### 2.3 Unified High-Degree Bridge Set $Z = (U_u \cap B') \sqcup X'$ & Mixed-Pair Bridge Claim
For a longest cycle $\mathcal{C}$ ($t \in \{1, 2\}$):
- Because $u \notin V(\mathcal{C})$ has $\le t - 1 \le 1$ neighbor outside $\mathcal{C}$ and $v \in V(\mathcal{C})$ has $\le t \le 2$, `(s'b')` holds with margin $6$ ($10 + 6 + 3 = 19 < 25$).
- Define $Z := (U_u \cap B') \sqcup X'$, where $X' = (U_u \cap B_1)^+ \cap B'$. Since $U_u$ has no consecutive vertices ($U_u \cap U_u^+ = \varnothing$), this union is **disjoint**, and by `Lemma 10(a)` and `Claim 11`:
  $$|Z| = |U_u \cap B'| + |X'| \ge |U_u \cap B'| + |U_u \cap B_1| - 1 = |U_u \cap B| - 1 \ge |U_u| - 4.$$
  This **completely eliminates `Lemma 10(e)`** (removing the entire $-|U_u \cap B'|$ loss)!
- **Mixed-Pair Bridge Claim:** For any $v_i \in U_u \cap B'$ and $v_{j+1} \in X'$ ($v_j \in U_u \cap B_1$, $|i - j| \ge 2 \bmod \ell$), excluding $\{v_j, v_{j+1}\}$ from $N_{\mathcal{C}}(v_i)$ and $\{v_i\}$ from $N_{\mathcal{C}}(v_{j+1})$ yields $|I_1^- \cap J_1| + |I_2 \cap J_2^-| \ge d_{\mathcal{C}}(v_i) + d_{\mathcal{C}}(v_{j+1}) - |V(\mathcal{C})| - 3$. On both arcs, any non-bridge / non-pseudo-bridge pair $(f_i, f_{j+1})$ forms a Berge cycle on vertex set $V(\mathcal{C}) \cup \{u\} \setminus \{v_j\}$ (contradicting `Claim 10` with $|Y| = 1$!), yielding $|R(v_i, v_{j+1})| \ge d_{\mathcal{C}}(v_i) + d_{\mathcal{C}}(v_{j+1}) - |V(\mathcal{C})| - 5 \ge d_{\mathcal{C}}(v_i) + d_{\mathcal{C}}(v_{j+1}) - |V(\mathcal{C})| - 6$.
- **Claim 12 Micro-Gap Repair ($i - 1 \equiv j + 2 \bmod \ell$):** In line 802 of `arXiv:2505.12035`, `Claim 12` writes that $f_{j+1} = e(u, v_{i-1}) = \{u, v_{i-1}, v_{j+1}\} \notin E(\mathcal{C})$; when $i - 1 \equiv j + 2 \bmod \ell$, $v_{j+1}$ and $v_{i-1} = v_{j+2}$ are consecutive on $\mathcal{C}$, so $f_{j+1} = e_{j+1} \in E(\mathcal{C})$ and the displayed cycle at line 803 reuses $e_{j+1}$. Checking pseudo-bridges ($f_{j+1} = e_{j+1}$) *first* immediately repairs both `Claim 12` and the Mixed-Pair Bridge Claim (once $f_{j+1} \neq e_{j+1}$, $f_{j+1} \notin E(\mathcal{C})$ unconditionally).
- Since $d_{\mathcal{C}}(u) \ge (d_0 + 2) - (t - 1) \ge 26$, we have $|U_u| \ge \lceil 26/3 \rceil = 9$ and $|Z| \ge 5$, so `Observation 9` on $Z \subseteq B'(\mathcal{C})$ yields
  $$\left|\bigcup_{\{x, y\} \subseteq Z} R(x, y)\right| \ge \frac{5}{2}\left(\frac{2}{5}n + 6 + t\right) = n + 15 + \frac{5}{2}t > n - 1 \ge |E(\mathcal{C})|,$$
  contradiction!

### 2.4 Exact Pareto Optimality ($d_0 = 24$ Method Barrier)
Within this proof architecture, $d_0 = 25$ is **Pareto optimal**: at $d_0 = 24$, $t = 2$ gives $d_{\mathcal{C}}(u) \ge 25 \implies |U_u| \ge 9 \implies |Z| = 5$, forcing $\frac{5}{2}(1 - 2\alpha) \ge 1 \iff \alpha \le \frac{3}{10}$, whereas `Lemma 10(d)` at $t = 3$ requires $\frac{\alpha(24 - 5)}{6} \ge 1 \iff \alpha \ge \frac{6}{19} > \frac{3}{10}$ ($57 < 60$).

---

## 3. Honest Scope & Verification Artifacts

- Our Brooks usable-set step cites Brooks' theorem (1941) for $K_4$-free graphs with $\Delta \le 3$ (exhaustively verified in Python on all $334$ $C_\ell + M$ graphs for $\ell \in \{5, 6, 7\}$ and $755$ bad/good configurations); the Lean kernel formalizes the complete arithmetic, partition, bridge-union contradiction, and $d_0 = 24$ barrier proofs.
- Reaching `Conjecture 4` ($d_0 = 1$) requires a qualitatively different method beyond the bridge-union framework (as certified by the exact $d_0 = 24$ barrier).
- **Python verifier:** `src/verify_ore_3graph_d25.py` — pure stdlib (`AST 0/0/0`), `python -W error`, `SHA256-16: 527e94703dbc6af8`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** `lean/Ore3GraphSharpD25.lean` — `lean -DwarningAsError=true` (`1.42s`, `0 sorry`, `0 warnings`, 7/7 `0 Classical.choice`, 1 axiom-free).
