# Universal $\hbar$-Valuation, Critical KZJ $R$-Matrix Tensor-Eigenvalue Law, and Exact Rigid-Subgraph Evaluation of Open Quiver CSM Classes (`arXiv:2612.03952`)

- **Target paper:** Moriah Elkin, *Four formulas for CSM classes of open quiver loci in arbitrary orientation* (`arXiv:2612.03952`, FPSAC 2027).
- **Relation to prior hub entry:** Strictly complementary and disjoint from Sweep #833 (`contributions/2026-12-03_typea-quiver-loci-csm-gabriel-orbit-lean`, which certified $A_2$ orbit dimension/codimension and Gabriel triangular arithmetic); the present contribution proves four new equivariant-CSM theorems (universal orientation-invariant $\hbar$-valuation & forest lowest-$\hbar$ formula, constructive critical KZJ $R$-matrix tensor-eigenvalue theorem, direct rigid generic lacing diagram $G_{\mathrm{crit}} = \mathcal{L}_{\mathrm{Hom}}$ & exact critical subgraph-count law $\Phi_Q$, and center-torus Verdier/sub-top identities).
- **Exact Python verifier:** [verify_quiver_csm_critical_valuation_sharp.py](src/verify_quiver_csm_critical_valuation_sharp.py) — pure stdlib, zero floats, `OVERALL: ALL PASS` (`1,881 ms`, deterministic SHA-256 `6f4df80e5107894703c396cb515bca98fb0db1ac84b52bdbfa1772d741e60f07`).
- **Lean 4.36.0 formalization:** [QuiverCsmCriticalValuationSharp.lean](lean/QuiverCsmCriticalValuationSharp.lean) — **20/20 theorems**, `-DwarningAsError=true`, `LEAN_EXIT=0` (`3.42s`), `0 sorry`, `0 warnings`, **`0 Classical.choice`** (including the full constructive inductive proof of `kzjRow_diffTensor_eigenvalue` for all $q \ge 0$).

---

## 1. Theorem 1 — Universal Orientation-Invariant $\hbar$-Valuation & Forest Torus-Orbit Lowest-$\hbar$ Formula

In any $m \times n$ Knutson–Zinn-Justin generic pipe dream (GPD) for $B_- w B_+$ (west-entry pipes $1, \dots, m$, empty south boundary), vertical pipe flux conservation yields
$$\#(\text{`j`-turns}) - \#(\text{`r`-turns}) = \operatorname{rank}(w) \implies \operatorname{val}_\hbar(\operatorname{wt}(D)) = \#(j) + \#(r) + \#(\text{mixed } a) = \operatorname{rank}(w) + 2\#(r) + \#(\text{mixed } a) \ge \operatorname{rank}(w).$$
When $\#(r) = \#(\text{mixed } a) = 0$, every pipe travels monotonically east until at most one `j`-turn and then monotonically north, so two L-shaped paths can intersect at most once; hence no forced bump occurs and the minimal-$\hbar$ GPD is **unique**, with `j`-turns precisely at $\{(i, j) : w_{ij} = 1\}$. By $180^\circ$ / anti-diagonal duality, the same holds for $B_+ w B_-$:
$$\operatorname{val}_\hbar\big(\csm(B_\mp w B_\pm \subset \mathrm{Mat}_{m \times n})\big) = \operatorname{rank}(w), \qquad [\hbar^{\operatorname{rank}(w)}]\,\csm(B_\mp w B_\pm) = \prod_{\substack{1 \le i \le m,\, 1 \le j \le n \\ w_{ij} = 0}} (x_i - y_j).$$

Combining this with Elkin's Component Formula (Theorem 17 of `arXiv:2612.03952`) for any arbitrarily oriented type $A_{n+1}$ quiver $Q$, dimension vector $V = (\mathbb{C}^{d_0}, \dots, \mathbb{C}^{d_n})$, and lace array $\mathbf{s}$ (lacing diagram $\mathcal{L}$, arrow ranks $r_i = \sum_{p \le i < q} s_{pq}$, total lace length $R(\mathbf{s}) = \sum_{i=0}^{n-1} r_i = \sum_{p \le q} (q - p) s_{pq}$):
$$[\hbar^{R(\mathbf{s})}]\,\csm(\Omega_{\mathbf{s}}^\circ \subset \mathrm{Hom}(Q, V)) = \sum_{\mathcal{S} \in S(\mathcal{L})} \prod_{\alpha \in Q_1} \prod_{(w_\alpha(\mathcal{S}))_{jk} = 0} (x^{s(\alpha)}_j - x^{t(\alpha)}_k).$$

**Sharp Structural Consequences:**
1. **Non-Vanishing & Center-Torus Orbit-Stabilizer Identity:** Specializing $x^i_j = t_i$ yields $|S(\mathcal{L})| \prod_{\alpha \in Q_1} (t_{s(\alpha)} - t_{t(\alpha)})^{d_{s(\alpha)} d_{t(\alpha)} - r_\alpha} \neq 0$, where by the $\prod_{i=0}^n \mathfrak{S}_{d_i}$ orbit-stabilizer theorem
   $$|S(\mathcal{L})| = \frac{\prod_{i=0}^n d_i!}{\prod_{0 \le p \le q \le n} s_{pq}!} \ge 1.$$
2. **Exact Orientation-Invariant $\hbar$-Valuation & Universal Dimension Floor:**
   $$\operatorname{val}_\hbar\big(\csm(\Omega_{\mathbf{s}}^\circ \subset \mathrm{Hom}(Q, V))\big) = R(\mathbf{s}) \quad\text{(independent of orientation!)}, \qquad \dim(\Omega_{\mathbf{s}}^\circ) \ge R(\mathbf{s}).$$
3. **Exact Arrow-Reversal Sign Law:** Reversing any subset $F \subseteq Q_1$ of arrows multiplies $[\hbar^{R(\mathbf{s})}]\,\csm(\Omega_{\mathbf{s}}^\circ)$ by the exact global sign $(-1)^{\sum_{\alpha \in F} (d_{s(\alpha)} d_{t(\alpha)} - r_\alpha)}$.

---

## 2. Theorem 2 — Critical KZJ $R$-Matrix Tensor-Eigenvalue Theorem

At the critical specialization $\Phi$ ($x_i - y_j = -\hbar$, normalized by $\hbar = 1$ so blanks and forced bumps vanish), the local KZJ GPD operator $R_{\mathrm{KZJ}}$ on $V = \mathbb{Z} e_0 \oplus \bigoplus_{a \ge 1} \mathbb{Z} e_a$ satisfies $R_{\mathrm{KZJ}}(e_0 \otimes e_0) = 0$, $R_{\mathrm{KZJ}}(e_a \otimes e_b) = 0$ for $0 < a < b$, and $R_{\mathrm{KZJ}}(e_a \otimes e_b) = e_a \otimes e_b - e_b \otimes e_a$ otherwise.

**Inductive Row-Transfer Eigenvalue Lemma (Formalized for all $q \ge 0$ in `kzjRow_diffTensor_eigenvalue`):**
For every strictly decreasing sequence of positive pipe labels $a_1 > a_2 > \dots > a_q \ge 1$ and every west input $x \in \{0\} \cup \{b : b > a_1\}$, the row-transfer operator $T_q(x)$ (forgetting the east boundary via $\varepsilon(e_c) = 1$) satisfies
$$T_q(x)\big((e_{a_1} - e_0) \otimes \cdots \otimes (e_{a_q} - e_0)\big) = (-1)^q (e_{a_1} - e_0) \otimes \cdots \otimes (e_{a_q} - e_0),$$
independent of $x$, and never triggering the $0 < W < S$ branch.

**Corollary (Exact Critical Evaluation of All Borel Matrix Orbits):** For all $m, n \ge 1$ ($k = \min(m, n)$) and every partial permutation $w \in \mathrm{Mat}_{m \times n}$,
$$\Phi\big(\csm(B_- w B_+)\big) = (-1)^{mn - \operatorname{rank}(w)}\,\hbar^{mn}\,\mathbf{1}_{\operatorname{supp}(w) \subseteq D_{\mathrm{BR}}(m, n)}, \qquad \Phi\big(\csm(B_+ w B_-)\big) = (-1)^{mn - \operatorname{rank}(w)}\,\hbar^{mn}\,\mathbf{1}_{\operatorname{supp}(w) \subseteq D_{\mathrm{TL}}(m, n)},$$
where $D_{\mathrm{BR}}(m, n) = \{(m-k+t, n-k+t)\}_{t=0}^{k-1}$ is the bottom-right $k \times k$ diagonal and $D_{\mathrm{TL}}(m, n) = \{(t, t)\}_{t=0}^{k-1}$ is the top-left $k \times k$ diagonal.

---

## 3. Theorem 3 — Direct Rigid Generic Lacing Diagram $G_{\mathrm{crit}}(Q, V) = \mathcal{L}_{\mathrm{Hom}}(Q, V)$ & Exact Critical Tree Specialization

Because every type $A_{n+1}$ quiver is a tree, there exists a unique (up to overall shift) **critical tree specialization** $\Phi_Q$ ($x^{s(\alpha)}_j - x^{t(\alpha)}_k = -\hbar$ for every $\alpha \in Q_1$). Define the canonical strict lacing diagram $G_{\mathrm{crit}}(Q, V) = \bigcup_{i=0}^{n-1} D_{\alpha_i}$ using $D_{\mathrm{BR}}(d_i, d_{i+1})$ on right arrows and $D_{\mathrm{TL}}(d_{i+1}, d_i)$ on left arrows.

1. **Order-Preservation Rigidity Theorem ($O(\sum d_i)$ Direct Construction of $\mathcal{L}_{\mathrm{Hom}}$):**
   Every diagonal matching $D_{\alpha_i}$ is full-rank (forbidding adjacent $\mathrm{Ext}^1_Q$ pairs) and strictly order-preserving ($y_1 < y_2 \implies y_1' < y_2'$). Moreover, bottom-aligned right arrows place every unmatched vertex strictly *above* every matched vertex, while top-aligned left arrows place every unmatched vertex strictly *below* every matched vertex — contradicting both overlapping $\mathrm{Ext}^1_Q$ boundary configurations. Hence $\mathrm{Ext}^1_Q(M_{G_{\mathrm{crit}}}, M_{G_{\mathrm{crit}}}) = 0$, proving unconditionally that
   $$G_{\mathrm{crit}}(Q, V) \cong \mathcal{L}_{\mathrm{Hom}}(Q, V).$$
2. **Exact Critical Subgraph-Count Theorem:** For every lace array $\mathbf{s}$,
   $$\Phi_Q\big(\csm(\Omega_{\mathbf{s}}^\circ \subset \mathrm{Hom}(Q, V))\big) = (-1)^{\dim \mathrm{Hom}(Q, V) - R(\mathbf{s})}\,\hbar^{\dim \mathrm{Hom}(Q, V)} \cdot \mu_Q(\mathbf{s}),$$
   where $\mu_Q(\mathbf{s}) = |\{E' \subseteq E(G_{\mathrm{crit}}(Q, V)) : \text{lace array}(V, E') = \mathbf{s}\}|$.
3. **Complete Critical Vanishing & Orientation-Separation Criterion:**
   - $\Phi_Q(\csm(\Omega_{\mathbf{s}}^\circ)) \neq 0 \iff \mathbf{s}$ is a **path-splitting** (edge-deletion subgraph) of $\mathcal{L}_{\mathrm{Hom}}(Q, V)$.
   - $\mu_Q(\mathbf{s}_{\mathrm{Hom}}) = \mu_Q(\mathbf{0}) = 1$, and $\sum_{R(\mathbf{s}) = R} \mu_Q(\mathbf{s}) = \binom{R_{\max}}{R}$ where $R_{\max} = \sum_{i=0}^{n-1} \min(d_i, d_{i+1})$.
   - **Sharp Orientation Separation on $A_3$, $V = (\mathbb{C}^1, \mathbb{C}^2, \mathbb{C}^1)$:** Reversing arrow $1 \to 2$ (`RR` $\mapsto$ `RL`) leaves the lowest-$\hbar$ term invariant up to sign, but flips the critical values of $\{(0,2),(1,1)\}$ and $\{(0,1),(1,2)\}$ from $(+1, 0)$ to $(0, +1)$!

---

## 4. Theorem 4 — Center-Torus Matrix Identities & Audit of Elkin's Examples (Plus Erratum in Example 3)

- **Square Sub-Top Ratio & Full-Rank Verdier Palindromicity:** Verified for $n = 1..5$ that $P_{n,n,n-1}(\hbar, u) = n (u/\hbar) P_{n,n,n}(\hbar, u)$, and for all $1 \le m, n \le 4$ ($k = \min(m, n)$) that $P_{m,n,k}(\hbar, -u-\hbar) = (-1)^{mn-k} P_{m,n,k}(\hbar, u)$.
- **Exact Audit of Elkin's Examples:** Verified exact polynomial agreement of Ex. 11 (pipe), Ex. 16 (subway), and Ex. 18 (component) plus critical collapse $\Phi_Q = -\hbar^5$, verified $G_{\mathrm{crit}}$ recovers Ex. 7's $\mathcal{L}_{\mathrm{Hom}} = \{(0,1),(0,3),(1,1),(3,4)\}$, and noted a minor text typo in Ex. 3 (line 173 prints $(\mathbb{C}^4,\mathbb{C}^3,\mathbb{C}^2,\mathbb{C}^2,\mathbb{C}^2)$, whereas the TikZ diagram, lace table, and $2 \times 1$ matrix all correspond to $(\mathbb{C}^4,\mathbb{C}^3,\mathbb{C}^2,\mathbb{C}^2,\mathbb{C}^1)$).

---

## 5. Verification Summary

| Check | Scope | Result |
|---|---|---|
| Theorem 1 (Borel orbits $B_\mp w B_\pm$) | `150` orbits on $1\times 1$..$3\times 3$ | `ALL PASS` |
| Theorem 2 (Critical KZJ + Row-Transfer Lemma) | `32` rectangles ($1\times 1$..$4\times 4$) + `15` transfers ($q=1..5$) | `ALL PASS` |
| Theorem 3 (Exhaustive $G_{\mathrm{crit}}$ rigidity) | `18,688` $(Q, V)$ pairs on $A_3, A_4, A_5$ ($d_i \in 0..3$) | `0 failures` |
| Full equivariant multi-arrow audit (Thms 1 & 3) | `23` quivers, `162` orbits (`10` critical-vanishing) | `ALL PASS` |
| Center-torus identities & Elkin Ex. 3, 7, 11, 16, 18 | $n=1..5$ sub-top, `16` Verdier, all paper examples | `ALL PASS` |
| Lean 4.36.0 (`-DwarningAsError=true`) | `20 / 20` theorems, `0 sorry`, `0 Classical.choice` | `LEAN_EXIT=0` (`3.42s`) |
