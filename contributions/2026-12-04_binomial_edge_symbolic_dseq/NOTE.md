# Symbolic Powers of Binomial Edge Ideals via $d$-Sequences: Combinatorial Proof of Corollary 6.7 & Vertex-Minimal $n = 8$ Net-Free Counterexample (`arXiv:2612.04627`)

- **Source Paper:** Marie Amalore Nambi & S. Selvaraja, *Symbolic powers of binomial edge ideals via $d$-sequences*, `arXiv:2612.04627` (`math.AC`, Dec 2026).
- **Date:** 2026-12-04 (MSI `knowledge-scout`, Cycle #261)
- **Verification Artifacts:**
  - Pure-stdlib zero-float exact verifier: [verify_binomial_edge_symbolic_dseq.py](src/verify_binomial_edge_symbolic_dseq.py) (`python -W error`, `OVERALL: ALL PASS`, `elapsed_ms = 742`, SHA-256 `8f8a31af41c3c7c28a3b9fac9fbfac3aa5e6b8e78a59ac02546513646453c063`).
  - Deterministic certificate: [binomial_edge_symbolic_dseq_cert.json](certificates/binomial_edge_symbolic_dseq_cert.json).
  - Constructive Lean 4.36.0 proof: [BinomialEdgeSymbolicDseq.lean](lean/BinomialEdgeSymbolicDseq.lean) (`20/20` theorems, zero external imports, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** verified via `#print axioms`).

---

## 1. Main New Results

### Theorem 1 (Claw-Free Net-Free Contact Graph Theorem — Direct Combinatorial Proof & Generalization of Corollary 6.7)
In Section 6 (lines 1924–1937 of `arXiv:2612.04627`), the authors deduce Corollary 6.7 (*every contact graph $H_W$ of a closed graph $G$ is bipartite*) only indirectly via algebraic symbolic-power equality $J_G^{(s)} = J_G^s$, and explicitly ask:
> *"For closed graphs we do not know a direct argument ... It would be of interest to have a combinatorial proof of Corollary 6.7."*

We give a **6-line purely combinatorial proof** that simultaneously generalizes Corollary 6.7 from closed graphs to **all claw-free, net-free graphs**:

1. **Lemma (Closed $\implies$ Claw-Free and Net-Free, directly from the HHHKR closed labelling $1 < \dots < n$):**
   - *Claw-free:* Among any $3$ distinct neighbors $a, b, c$ of $v$, by Pigeonhole at least two lie on the same side of $v$ ($< v$ or $> v$), forcing an edge between them by Closed-Left/Closed-Right.
   - *Net-free:* In any triangle $w_1 < w_2 < w_3$ with pendant neighbor $u_2$ at $w_2$, either $u_2 < w_2$ (forcing $\{w_1, u_2\} \in E(G)$) or $u_2 > w_2$ (forcing $\{w_3, u_2\} \in E(G)$).
2. **Two-Anchor Component Dichotomy:** Let $G$ be **any claw-free, net-free graph** and $W \subseteq V(G)$ any anchored set with contact graph $H_W$. Let $b \in W$ and let $a, c \in N_{H_W}(b)$ be distinct neighbors of $b$ in $H_W$, so $C_a \ne C_b$ and $C_c \ne C_b$. Pick an anchor neighbor $u_b \in C_b \cap N_G(b)$. Since $a, c$ are anchored to $C_a, C_c \ne C_b$, $u_b$ is non-adjacent to both $a$ and $c$. Because $G$ is claw-free, $\{b; a, c, u_b\}$ cannot be an induced $K_{1,3}$, forcing $\{a, c\} \in E(G)$. If $C_a \ne C_c$, then $C_a, C_b, C_c$ are pairwise distinct and $\{a, b, c\}$ is a triangle in $H_W$, which yields an induced net in $G$ by Proposition 6.4 — contradiction! Hence **$C_a = C_c$**.
3. **Canonical $2$-Coloring:** Consequently, along any walk in a connected component $K$ of $H_W$, the anchor components alternate between at most **two** components $C_1 \ne C_2$ of $G - W$. Partitioning $V(K)$ into $\{w : C_w = C_1\} \sqcup \{w : C_w = C_2\}$ gives a valid $2$-coloring of $K$, so **$H_W$ is bipartite**! $\square$

*Sharpness:* Even for $6$-vertex **closed** graphs, $H_W$ need NOT be a forest (witnessed by a $6$-vertex closed graph with $H_W = C_4 = K_{2,2}$) and need NOT be complete bipartite (witnessed by a $6$-vertex closed graph with $H_W = P_4$). Exhaustively verified across ALL `193` connected closed graphs on $n = 4..7$ (Catalan $5, 14, 42, 132$, totaling **`8,939` anchored pairs `(G, W)`**, `max_anchor_components_per_HW_component = 2`, `0` violations) plus `84` non-chordal claw-free net-free anchored pairs ($C_5, C_6, C_7$, triangular prism $L(K_{2,3})$).

---

### Theorem 2 (Vertex-Minimal $n = 8$ Net-Free Counterexample $G_8$ & Chromatic Anchor Family $G_{2k+4}$)
In Corollary 6.3(3) & Remark 6.4(b), the authors construct the whisker graph $C_{2k+1}^*$ on **$4k + 2$ vertices** ($10$ vertices and `21` minimal primes for $C_5^*$) to answer [ERT, Question 5.6] in the negative. We prove an **exact vertex-order lower bound** and construct a strictly smaller **chromatic anchor family** achieving it:

1. **Exact Minimum Order ($n \ge 8$):** If $G$ is net-free and admits an anchored set $W$ with non-bipartite contact graph $H_W$, then $H_W$ is triangle-free (by Proposition 6.4 / Remark 6.4(a)), so its shortest odd cycle has length $2k + 1 \ge 5$, giving $|W| \ge 5$. Moreover, the map $w \mapsto C_w$ is a proper vertex coloring of $H_W$, requiring $\ge \chi(C_{2k+1}) = 3$ distinct components in $G - W$, hence $|V(G) \setminus W| \ge 3$ and
   $$|V(G)| = |W| + |V(G) \setminus W| \ge (2k + 1) + 3 = 2k + 4 \ge 8.$$
2. **Chromatic Anchor Family $G_{2k+4}$ ($k \ge 2$):** Attach only **3 anchor vertices** $a, b, c$ to $C_{2k+1} = (w_0, \dots, w_{2k})$ via a proper $3$-coloring: $N(a) = \{w_0, w_2, \dots, w_{2k-2}\}$, $N(b) = \{w_1, w_3, \dots, w_{2k-1}\}$, $N(c) = \{w_{2k}\}$. Then:
   - $G_{2k+4}$ is **triangle-free** (hence **net-free**), has $2k + 4$ vertices (saving $2k - 2$ vertices over $C_{2k+1}^*$'s $4k + 2$), and has an asteroidal triple $\{a, b, c\}$ (so $S/J_{G_{2k+4}}$ is not $F$-pure in any characteristic).
   - $W = V(C_{2k+1})$ is anchored with $H_W = C_{2k+1}$, so by Theorem 6.2, **$J_{G_{2k+4}}^{(s)} \ne J_{G_{2k+4}}^s$ for all $s \ge k + 1$** and **$\rho(J_{G_{2k+4}}) \ge \frac{2(k+1)}{2k+1}$**.
   - At $k = 2$, **$G_8$** has ONLY **$8$ vertices, $10$ edges, and `16` minimal primes** (vs $10$ vertices and `21` minimal primes for $C_5^*$!). Crucially, combining [ERT]'s exhaustive verification that $J_G^{(2)} = J_G^2 \iff \text{net-free}$ for all graphs on $\le 8$ vertices with Theorem 6.2(2) immediately yields
     $$J_{G_8}^{(2)} = J_{G_8}^2 \quad \text{AND} \quad J_{G_8}^{(s)} \ne J_{G_8}^s \quad \forall s \ge 3, \qquad \rho(J_{G_8}) \ge \frac{6}{5},$$
     making $G_8$ a **provably vertex-minimal** net-free graph with non-bipartite contact graph separating $J_G^{(2)} = J_G^2$ from $J_G^{(3)} = J_G^3$!
   - Generally, for ANY graph $H$ with proper $\chi(H)$-coloring, the chromatic anchor graph $H^\chi$ on $|V(H)| + \chi(H)$ vertices realizes $H_W = H$ (e.g., Petersen $P_{10}^\chi$ on $13$ vertices vs $20$ for $P_{10}^*$, triangle-free and net-free).

---

## 2. Exact Verification Summary (`verify_binomial_edge_symbolic_dseq.py` & `BinomialEdgeSymbolicDseq.lean`)

- **Check 1:** All `193` connected closed graphs ($n = 4..7$, Catalan `5, 14, 42, 132`) and `8,939` anchored pairs + `84` non-chordal claw-free net-free anchored pairs + sharpness witnesses $H_W = C_4$ and $H_W = P_4$.
- **Check 2:** Chromatic anchor family $G_8, G_{10}, G_{12}, G_{14}$ (`k = 2..5`), exact minimal-prime counts $|\mathcal{C}(G_8)| = 16$ vs $|\mathcal{C}(C_5^*)| = 21$, $13$-vertex triangle-free Petersen $P_{10}^\chi$, exhaustive `0/1024` non-bipartite contact graphs on $n = 5$.
- **Check 3:** Exact cut-set admissibility criterion (`Theorem 4.2`) verified on Type I trees, Type II unicyclic, and **NEW Type III bicyclic** graphs; exhaustive `0/720` $d$-orderings for $K_4$, $K_{2,3}$, net $K_3^*$, and $K_{1,3} \sqcup K_{1,3}$.
- **Check 4:** Exact cut-set prime height & dimension spectra for $C_3..C_7$ (`1, 3, 6, 12, 22` cut sets).
- **Check 5:** Exact multivariate $\mathbb{Z}$-polynomial verification of all 4 local algebraic identities (including eq. `(6.1)` monomialization and Plücker identities), odd-cycle monomial symbolic membership on $C_5, C_7$, and exact rational resurgence bounds $2(m-1)/m$ ($m = 3..12$) and $2(k+1)/(2k+1)$ ($k = 1..10$).
- **Lean 4.36.0 (`20/20`, `2.33 s`, `0 sorry`, `0 Classical.choice`, `2` axiom-free):** Formalizes `T1`–`T4` (closed $\implies$ claw-free & net-free, anchor equality, canonical $2$-coloring), `T5`–`T8` ($n \ge 8$, chromatic anchor savings, valid $3$-coloring of $C_{2k+1}$), `T9`–`T10` (exact integer polynomial identities `(6.1)` & Plücker), and `T11`–`T20` (heights, RSOP count, class $\mathcal{D}$ cycle rank, constant depths, odd-cycle monomial obstruction, resurgence bounds, exact counts).
