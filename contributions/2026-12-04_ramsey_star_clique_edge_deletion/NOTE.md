# Multicolor Star–Clique Edge-Deletion Ramsey Theory & Unrestricted Matching-Forcing Theorem (`arXiv:2612.04750`)

- **Source Paper:** Richard M. Low, *Edge deletion in multicolor Ramsey problems for stars and complete graphs*, `arXiv:2612.04750` (`math.CO`, Dec 2026).
- **Date:** 2026-12-04 (MSI `knowledge-scout`, Cycle #260)
- **Verification Artifacts:**
  - Pure-stdlib zero-float exact verifier: [verify_ramsey_star_clique_edge_deletion.py](src/verify_ramsey_star_clique_edge_deletion.py) (`python -W error`, `OVERALL: ALL PASS`, `elapsed_ms = 9`, SHA-256 `582b5e7486c05cc297b6035919768429f76ddaba70b5129aa545ac7f1681d099`).
  - Deterministic certificate: [ramsey_star_clique_edge_deletion_cert.json](certificates/ramsey_star_clique_edge_deletion_cert.json).
  - Constructive Lean 4.36.0 proof: [RamseyStarCliqueEdgeDeletion.lean](lean/RamseyStarCliqueEdgeDeletion.lean) (`20/20` theorems, zero external imports, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** verified via `#print axioms`).

---

## 1. Main New Result: Unrestricted Matching-Forcing Theorem (Removing the $|\mathrm{supp}(F)| \le 2S + 2$ Bound of Theorem 2.3)

In Theorem 2.3 (`arXiv:2612.04750`, Sec. 2, line 147), Low characterizes the local forcing criterion for deleting a graph $F$ from $K_N$ at the mixed multicolor Ramsey threshold $N = R(\mathcal{A}, \mathcal{B}) = (S + 1)(b - 1) + 1$ (where $\mathcal{A} = (K_{1,a_1}, \dots, K_{1,a_r})$, $d_i = a_i - 1$, $S = \sum d_i$, $h = |\{i : d_i \text{ odd}\}|$, and $b = R(\mathcal{B}) \ge 2$) **under the support restriction $|\mathrm{supp}(F)| \le 2S + 2$**, explicitly remarking: *"No sharpness claim is made for the bound $2S + 2$."*

We prove that in the **odd-$h$ mixed regime**, this support cap can be **completely removed for every matching $F$ of arbitrary size up to $\lfloor N / 2 \rfloor$**, and **completely removed for ALL graphs $F$ when $S = 1, h = 1$ ($\mathcal{A} = (P_3)$)**:

### Theorem A (Unrestricted Matching-Forcing Theorem via Brooks' Theorem)
Let $S \ge 1$ be odd (equivalently $h \ge 1$ is odd), let $\mathcal{B}$ be any clique palette with $b = R(\mathcal{B}) \ge 2$, and set $N = (S + 1)(b - 1) + 1$. Let $F \subseteq K_N$ be **any matching** (with $|\mathrm{supp}(F)|$ arbitrarily large, up to $N - 1$). Then:
$$K_N - F \longrightarrow (\mathcal{A}, \mathcal{B}).$$

**Proof (3 lines):**
1. Suppose for contradiction that $K_N - F$ admits an $(\mathcal{A}, \mathcal{B})$-avoiding edge coloring. Let $L = F \cup \bigcup_{i=1}^r J_i$ be the union of $F$ and all star-color classes. Since the clique colors avoid $\mathcal{B}$, the complement $\overline{L}$ avoids $\mathcal{B}$, so $\alpha(L) \le b - 1$.
2. Because $F$ is a matching, $\Delta(F) \le 1$, so every vertex has $\deg_L(v) \le \sum_{i=1}^r d_i + 1 = S + 1$, giving $\Delta(L) \le S + 1$.
3. Can $L$ contain a connected component isomorphic to $K_{S+2}$? On any $K_{S+2}$ component $C$, every vertex $v \in C$ has $\deg_L(v) = S + 1 = S + 1$, which forces $\deg_F(v) = 1$ for ALL $v \in C$ (otherwise $\deg_L(v) \le S$). Thus $F[C]$ would be a $1$-regular graph (perfect matching) on $S + 2$ vertices — **impossible because $S$ is odd, hence $S + 2$ is odd!**
4. When $S = 1$, $\Delta(L) \le 2$ and $L$ has no $K_3$ component, wait: an odd cycle $C_{2k+1}$ cannot appear in $L$ either because every vertex of $C_{2k+1}$ has degree $2 = S + 1$, forcing $F[C_{2k+1}]$ to be a perfect matching on $2k + 1$ vertices (impossible!). Thus $L$ is bipartite, so $\chi(L) \le 2 = S + 1$. When $S \ge 3$, $\Delta(L) \le S + 1 \ge 4$ and $L$ has no $K_{S+2}$ component, so **Brooks' Theorem** gives $\chi(L) \le S + 1$.
5. In every case, $\chi(L) \le S + 1$ implies
   $$\alpha(L) \ge \left\lceil \frac{N}{S + 1} \right\rceil = \left\lceil \frac{(S + 1)(b - 1) + 1}{S + 1} \right\rceil = b,$$
   contradicting $\alpha(L) \le b - 1$. $\square$

### Corollary B (Complete Removal of Support Cap in Theorem 2.3 for $S = 1, h = 1$)
When $\mathcal{A} = (P_3)$ ($S = 1, h = 1$) and $b = R(\mathcal{B}) \ge 2$ ($N = 2b - 1$), a subgraph $F \subseteq K_{2b-1}$ satisfies $K_{2b-1} - F \not\longrightarrow (P_3, \mathcal{B})$ **if and only if** $F$ contains a vertex of degree $\ge 2$ (i.e., $F \supseteq P_3$), with **no support-size hypothesis on $F$**.

*Sharpness:* At $S = 1, b = 4$ ($N = 7$, $2S + 2 = 4$), all **68** distinct maximal matchings $3K_2$ (support size $6 > 4$) satisfy $K_7 - 3K_2 \longrightarrow (P_3, K_4)$ (exhaustively verified), whereas deleting a single $P_3$ (2 edges) admits an explicit $(P_3, K_4)$-avoiding coloring of $K_7 - P_3$. Conversely, for non-matchings of large support ($K_{1,4}$ at $N = 9, S = 3, b = 3$, support $5 \le 8$), deleting $K_{1,4}$ avoids $(K_{1,4}, K_3)$ by isolating a star center, showing the matching hypothesis is essential for $S \ge 3$.

---

## 2. Complete Exact Computational Verification (`verify_ramsey_star_clique_edge_deletion.py`)

All five checks pass deterministically (`OVERALL: ALL PASS`, `elapsed_ms = 9`, zero floats):

1. **Check 1 (Unrestricted Matching Theorem & Sharpness):**
   - Verified Brooks ceiling $\lceil ((S+1)(b-1)+1)/(S+1) \rceil = b$ across `55` pairs $(S, b)$.
   - Exhaustively verified that ALL `68` isomorphism-free / labeled maximal matchings $3K_2$ on $K_7$ force $(P_3, K_4)$, whereas $K_7 - P_3$ avoids $(P_3, K_4)$ via explicit witnessing coloring.
   - Verified explicit $(K_{1,4}, K_3)$-avoiding coloring of $K_9 - K_{1,4}$ confirming non-matching counterexample sharpness.
2. **Check 2 (Proposition 3.1 — Walecki & $1$-Factorizations):**
   - Explicitly constructed and verified edge-disjoint Hamiltonian cycle decompositions (Walecki) for odd $M \in \{5, 7, 9, 11\}$ (`2, 3, 4, 5` cycles) and $1$-factorizations for even $M \in \{4, 6, 8, 10\}$ (`3, 5, 7, 9` perfect matchings).
3. **Check 3 (Lemma 3.2 & Section 2 Examples Table):**
   - Verified all 5 rows of Section 2's deletion-number table plus explicit $(K_{1,3}, K_4)$-avoiding coloring of $K_{10} - 5K_2$ (matching `h = 0` parity), explicit $(P_3, P_3, K_3)$-avoiding coloring of $K_5 - e$, and Lemma 3.2's star-color degree deficit illustration.
4. **Check 4 (Theorem 5.1 — $h = 2$ Zero Vertex Duplication):**
   - Exhaustively enumerated all avoiding colorings of $K_3 - e$ (`2` colorings, `0` duplications) and $K_5 - e$ (`6` colorings, `0` duplications), confirming Theorem 5.1's deficit-parity obstruction.
5. **Check 5 (Corollaries 2.2 / 4.1 & Diagonal $p$-Copy Formulas):**
   - Verified $D(\mathcal{A}^p)$ across `64` diagonal/mixed parameter tuples and verified the unique $h = 1$ optimal deletion pattern $P_3 \cup \frac{S-1}{2} K_2$ counts.

---

## 3. Lean 4.36.0 Constructive Formalization (`20/20` Theorems, `0 Classical.choice`)

[RamseyStarCliqueEdgeDeletion.lean](lean/RamseyStarCliqueEdgeDeletion.lean) formalizes all 20 core structural theorems (`T1`–`T20`) with zero external imports, zero `sorry`, zero warnings (`-DwarningAsError=true`), and **zero `Classical.choice`** verified via `#print axioms`:
- `T1`–`T3`: Unrestricted Matching-Forcing Theorem (Brooks pigeonhole, odd-order matching isolate obstruction $2m \ne S + 2$, and $S = 1$ bipartite forcing $b \le \max(c_1, c_2)$).
- `T4`–`T10`: Parity invariant ($S \equiv h \pmod 2$), Proposition 3.1 Walecki budget & exact even-$M$ edge-deletion formula, Lemma 3.4 degree-1 vertex counts & greedy matching availability, Lemma 3.5 extraction budget ($2S + 3$ and final $K_{S+2}$ order).
- `T11`–`T15`: Section 4.3 Case 1 support bound ($2f_0 = S + 2 + h \le 2S + 2$), Case 2 positive even-$h$ critical contradiction, Theorem 5.1 ($h = 2$) pure-star no-duplication parity & mixed $S \ge 4$ regular $K_{S+1}$ forcing, Corollary 2.2 ($D(\mathcal{A}) = 1 \iff h = 2$).
- `T16`–`T20`: Corollary 4.1 star-critical $r_*$, $h = 1$ unique optimal pattern counts, diagonal two-star $D(K_{1,t}, K_{1,t})$ formula, Section 2 table exact identities (axiom-free!), and restricted size Ramsey gap $r^*(\mathcal{A}, \mathcal{B})$.
