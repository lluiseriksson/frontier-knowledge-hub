# Exact Component-Deficit Hierarchy, Sharp $k \le n$ Ceiling, Doubled Non-Degenerate Deficit Law, and Uniform All-$n \ge 5$ Construction for Pairwise Incomparable and Uncomplemented Families (`arXiv:2611.37859`)

**Author:** Lluis Eriksson (`editor@airr.science`)  
**Date:** 2026-11-30  
**Target Paper:** Julia Böttcher, Pedram Noohi, Jozef Skokan, & John Talbot, *Pairwise incomparable and uncomplemented families*, [`arXiv:2611.37859v1`](https://arxiv.org/abs/2611.37859) (Nov 2026) — resolving Hilton's 1976 conjecture.  
**Verification Artifacts:**
- Zero-float pure-stdlib Python verifier: [`src/verify_incomparable_deficit.py`](src/verify_incomparable_deficit.py) (`OVERALL: ALL PASS`, `SHA256-16: b3422ead1bb86980`, AST-audited `0` float literals / `0 float()` / `0 ast.Div`)
- Zero-dependency Lean 4.36.0 kernel: [`lean/IncomparableDeficit.lean`](lean/IncomparableDeficit.lean) (`-DwarningAsError=true`, **12/12 theorems**, `0 sorry`, `0 warnings`, **`0 Classical.choice`**)

**License:** CC-BY-4.0 (note) / MIT (Python & Lean verification artifacts).

---

## 1. Context and Summary of Main Results

For families $\mathcal{A}_1, \dots, \mathcal{A}_k \subseteq 2^{[n]}$ that are **uncomplemented** ($\bar{A} \notin \mathcal{A}_i$ for $A \in \mathcal{A}_i$) and **pairwise incomparable** ($A \in \mathcal{A}_i, B \in \mathcal{A}_j, i \neq j \implies A \not\subseteq B, B \not\subseteq A$), Böttcher, Noohi, Skokan, and Talbot (`arXiv:2611.37859v1`) proved:
- **Hilton's Conjecture:** $\sum_{i=1}^k |\mathcal{A}_i| \le 2^{n-1}$.
- **Theorem 1.2 (`Theorem Main`) + Proposition 1.3 (`Proposition tight`):** If $k \ge 3$ families are non-empty, then $\sum_{i=1}^k |\mathcal{A}_i| \le 2^{n-1} - 1$, which is tight whenever $3 \le k \le n$.
- **Theorem 1.4 (`Theorem 3rd`) + Conclusion:** If $k \ge 3$ families are **non-degenerate** (for every $i \neq j$, there exists $A \in \mathcal{A}_i$ with $\bar{A} \in \mathcal{A}_j$), then $\sum_{i=1}^k |\mathcal{A}_i| \le 2^{n-1} - 2$; and for $n \ge 6$ there exists a non-degenerate triple of total size $2^{n-1} - 4$ (with $|\mathcal{A}_2| = 5$).

Their core engine is the non-negative downset deficit
$$\Delta(\mathcal{D}, \mathcal{I}) := |\mathcal{D} \cap \mathcal{I}| - |\mathcal{C}| - |d(\mathcal{C})| \ge 0 \qquad (\mathcal{C} := \mathcal{D} \cap \overline{\mathcal{I}}),$$
where $d(\mathcal{C})$ counts complementary pairs $\{A, \bar{A}\} \subseteq \mathcal{C}$ lying in distinct connected components of the comparability graph $G(\mathcal{C})$, together with the exact slice-splitting identity $\Delta(\mathcal{D}, \mathcal{I}) = \Delta(\mathcal{D}_0^x, \mathcal{I}_1^x) + \Delta(\mathcal{D}_1^x, \mathcal{I}_0^x) + \gamma_x$ ($\gamma_x \ge 0$) and Lemma `2comp` ($\Delta(\mathcal{D}, \mathcal{I}) = 0 \implies c(\mathcal{C}) \le 2$).

We extend this machinery across five unconditional theorems:

### Theorem 1 (Exact Component-Deficit Hierarchy via the Binary Merge-Sort Function)
For $t \ge 1$, let $g_{\mathrm{merge}}(t) := t\lfloor \log_2 t \rfloor + 2(t - 2^{\lfloor \log_2 t \rfloor})$ be the binary merge-sort cost function (OEIS A003314; equivalently $g_{\mathrm{merge}}(1) = 0$ and $g_{\mathrm{merge}}(m + 1) = g_{\mathrm{merge}}(m) + \lfloor \log_2 m \rfloor + 2$). For $n \ge 3$ and $t \ge 0$, define
$$F(n, t) := \begin{cases} 2 & \text{if } t = 0, \\ t \cdot n - g_{\mathrm{merge}}(t) & \text{if } 1 \le t \le 2^{n-3}, \\ 3 \cdot 2^{n-3} & \text{if } t > 2^{n-3}. \end{cases}$$
Then for **every** $n \ge 3$, **every** pair of downsets $\mathcal{D}, \mathcal{I} \subseteq 2^{[n]}$, and $\mathcal{C} = \mathcal{D} \cap \overline{\mathcal{I}}$ with $\Delta(\mathcal{D}, \mathcal{I}) \le t$, the number of connected components $c(\mathcal{C})$ of $G(\mathcal{C})$ satisfies
$$c(\mathcal{C}) \le F(n, t) \le t(n - 1) + 1.$$
In particular:
- **$\Delta \le 1$:** $c(\mathcal{C}) \le F(n, 1) = n$ for all $n \ge 3$ (sharp for every $n \ge 3$).
- **$\Delta \le 2$:** $c(\mathcal{C}) \le F(n, 2) = 2n - 2$ for all $n \ge 4$ (sharp at $n = 4$: $2(4) - 2 = 6 = \binom{4}{2}$).
- **$\Delta \le 3$:** $c(\mathcal{C}) \le F(n, 3) = 3n - 5$ for all $n \ge 5$ (and $6$ at $n = 4$).

### Theorem 2 (Exact Sharpness of $k \le n$ in `Proposition tight` & Multi-Family Deficit Law)
Let $\mathcal{A}_1, \dots, \mathcal{A}_k \subseteq 2^{[n]}$ ($n \ge 3, k \ge 3$) be non-empty, uncomplemented, pairwise incomparable families.
1. **Exact $k \le n$ Ceiling:** If $\sum_{i=1}^k |\mathcal{A}_i| = 2^{n-1} - 1$, then necessarily **$k \le n$**. Equivalently, for **every** $n \ge 3$ and **every** $k \ge n + 1$,
   $$\sum_{i=1}^k |\mathcal{A}_i| \le 2^{n-1} - 2,$$
   proving that the range $3 \le k \le n$ in Proposition 1.3 of `arXiv:2611.37859v1` is **exact and unimprovable**.
2. **Universal Multi-Family Deficit Law:** Setting $t_{\min}(n, k) := \min\{t \ge 1 : F(n, t) \ge k\}$,
   $$\sum_{i=1}^k |\mathcal{A}_i| \le 2^{n-1} - t_{\min}(n, k) \le 2^{n-1} - \left\lceil \frac{k - 1}{n - 1} \right\rceil.$$
   In particular, $\sum_{i=1}^k |\mathcal{A}_i| \le 2^{n-1} - 3$ for all $k \ge 2n - 1$, $\le 2^{n-1} - 4$ for all $k \ge 3n - 4$, and $\le 2^{n-1} - 5$ for all $k \ge 4n - 7$.

### Theorem 3 (Doubled Deficit Law for Non-Degenerate $k$-Family Systems, $k \ge 4$)
Let $\mathcal{A}_1, \dots, \mathcal{A}_k \subseteq 2^{[n]}$ ($n \ge 4, k \ge 4$) be non-empty, uncomplemented, pairwise incomparable, and **non-degenerate**. Then:
1. For **every** coordinate $x \in [n]$, at most one family can lie entirely in $\{S : x \in S\}$ and at most one can lie entirely in $\{S : x \notin S\}$; hence **both** slices satisfy $c(\mathcal{C}_0^x) \ge k - 1$ and $c(\mathcal{C}_1^x) \ge k - 1$.
2. This gives an immediate **4-line proof** of Theorem 1.4 ($\sum |\mathcal{A}_i| \le 2^{n-1} - 2$) for all $k \ge 4$, and upgrades it to the **Doubled Deficit Law**:
   $$\sum_{i=1}^k |\mathcal{A}_i| \le 2^{n-1} - 2\,t_{\min}(n - 1, k - 1) \le 2^{n-1} - 2\left\lceil \frac{k - 2}{n - 2} \right\rceil.$$
   In particular, for **all** non-degenerate $k \ge n + 1$, $\sum_{i=1}^k |\mathcal{A}_i| \le 2^{n-1} - 4$; for **all** non-degenerate $k \ge 2n - 2$ ($n \ge 5$), $\sum_{i=1}^k |\mathcal{A}_i| \le 2^{n-1} - 6$.

### Theorem 4 (Singleton/Co-Singleton Exclusion & Complete Small-$n$ Non-Degenerate Classification)
1. **Universal Singleton/Co-Singleton Exclusion:** In any non-degenerate pairwise incomparable system with $k \ge 3$ families in $2^{[n]}$, **no** singleton $\{x\}$ and **no** co-singleton $[n] \setminus \{x\}$ can belong to $\bigcup_{i=1}^k \mathcal{A}_i$. Hence $2 \le |A| \le n - 2$ for every $A \in \bigcup_{i=1}^k \mathcal{A}_i$.
2. **Exact Classification for $n \le 5$:**
   - $n \le 3$: **no** non-degenerate $k \ge 3$ system exists.
   - $n = 4$: the exact maximum is **$6 = 2^{4-1} - 2$** (proving Theorem 1.4's upper bound $2^{n-1} - 2$ is **attained at $n = 4$**, uniquely for $k = 3$ via partitioning $\binom{[4]}{2}$ into 3 complementary-free pairs; no $k \ge 4$ exists).
   - $n = 5$: the exact maximum for $k = 3$ is **$12 = 2^{5-1} - 4$** (exhaustive exact verification over all 72 symmetry-reduced witness triples: neither $14$ nor $13$ is attainable!), and **no $k \ge 4$ non-degenerate system exists** at $n = 5$.
   - $n = 6$: $k = 4$ and $k = 5$ non-degenerate systems first appear (realized by partitioning the 10 complementary pairs of $\binom{[6]}{3}$ along $K_5$), and across all 10 non-isomorphic $m = 4$ bulk product liftings of size $8$, the exact maximum is $2^{n-1} - 4$.

### Theorem 5 (Uniform All-$n \ge 5$ Non-Degenerate Construction of Size $2^{n-1} - 4$ with Constant $|\mathcal{A}_2| = 4$)
For **every** $n = 4 + q \ge 5$ ($q \ge 1$), write $Q := [n] \setminus [4]$ and partition $2^Q = \{\emptyset\} \sqcup \mathcal{M}_Q \sqcup \{Q\}$ where $\mathcal{M}_Q := 2^Q \setminus \{\emptyset, Q\}$ has size $2^q - 2$. Define:
$$\begin{aligned}
\mathcal{A}_1 &:= \bigl(\{1, 12\} \vee \mathcal{M}_Q\bigr) \;\cup\; \bigl(\{1, 2, 12\} \vee \{Q\}\bigr), \\
\mathcal{A}_2 &:= \{13, 14, 124, 134\}, \\
\mathcal{A}_3 &:= \bigl(\{3, 23, 4, 24, 34, 234\} \vee \mathcal{M}_Q\bigr) \;\cup\; \{23, 234\} \;\cup\; \bigl(\{3, 4, 34\} \vee \{Q\}\bigr).
\end{aligned}$$
Then for **every** $n \ge 5$, $(\mathcal{A}_1, \mathcal{A}_2, \mathcal{A}_3)$ is uncomplemented, pairwise incomparable, and non-degenerate (with witness pairs $\{134, 2 \cup Q\}$, $\{124, 3 \cup Q\}$, $\{234, 1 \cup Q\}$ valid even when $\mathcal{M}_Q = \emptyset$ at $n = 5$!), with exact cardinalities
$$|\mathcal{A}_1| = 2^{n-3} - 1, \qquad |\mathcal{A}_2| = 4, \qquad |\mathcal{A}_3| = 3 \cdot 2^{n-3} - 7, \qquad |\mathcal{A}_1| + |\mathcal{A}_2| + |\mathcal{A}_3| = 2^{n-1} - 4.$$
This extends the Conclusion of `arXiv:2611.37859v1` from $n \ge 6$ ($|\mathcal{A}_2| = 5$) down to **all $n \ge 5$** (matching the exact maximum $12$ at $n = 5$!) with strictly smaller constant middle family $|\mathcal{A}_2| = 4$. At $n = 6$, we also record an explicit minimal-middle-family system of sizes $(13, 2, 13)$ ($|\mathcal{A}_2| = 2$, the absolute minimum possible for any non-degenerate $k = 3$ family!) attaining $28 = 2^{6-1} - 4$.

---

## 2. Proofs

### 2.1 Proof of Theorem 1 (Component-Deficit Hierarchy)
We induct on $n \ge 3$ simultaneously over all $t \ge 0$ and all pairs of downsets $\mathcal{D}, \mathcal{I} \subseteq 2^{[n]}$ with $\Delta(\mathcal{D}, \mathcal{I}) \le t$.

- **Base case $n = 3$:** For $t = 0$, Lemma `2comp` of `arXiv:2611.37859v1` gives $c(\mathcal{C}) \le 2 = F(3, 0)$. For $t \ge 1$, picking one representative per connected component of $G(\mathcal{C})$ yields an antichain in $2^{[3]}$, so by Sperner's theorem $c(\mathcal{C}) \le \binom{3}{1} = 3 = F(3, t)$.
- **Inductive step ($n \to n + 1$, $n \ge 3$):** For $t = 0$, Lemma `2comp` gives $c(\mathcal{C}) \le 2 = F(n + 1, 0)$. Now let $t \ge 1$, fix any coordinate $x \in [n + 1]$ with $Q = [n + 1] \setminus \{x\}$, and write
  $$t \ge \Delta(\mathcal{D}, \mathcal{I}) = t_0 + t_1 + \gamma_x, \qquad t_0 := \Delta(\mathcal{D}_0^x, \mathcal{I}_1^x) \ge 0,\; t_1 := \Delta(\mathcal{D}_1^x, \mathcal{I}_0^x) \ge 0,\; \gamma_x \ge 0.$$
  Every connected component of $G(\mathcal{C}_0^x)$ or $G(\mathcal{C}_1^x)$ lies inside a single connected component of $G(\mathcal{C})$, so $c(\mathcal{C}) \le c(\mathcal{C}_0^x) + c(\mathcal{C}_1^x)$, with strict improvement whenever at least one component crosses between $\mathcal{C}_0^x$ and $\mathcal{C}_1^x$:
  1. **Subcase $t_0 \ge 1$ and $t_1 \ge 1$:** Then $t_0 + t_1 \le t$, so by the induction hypothesis and `FBound_step_split` + `FBound_mono`,
     $$c(\mathcal{C}) \le F(n, t_0) + F(n, t_1) \le F(n + 1, t_0 + t_1) \le F(n + 1, t).$$
  2. **Subcase $\gamma_x \ge 1$ and one of $t_0, t_1$ is $0$ (say $t_1 = 0$):** Then $t_0 \le t - 1$, $c(\mathcal{C}_1^x) \le 2$, and by `FBound_step_gamma` + `FBound_mono`,
     $$c(\mathcal{C}) \le F(n, t_0) + 2 \le F(n + 1, t_0 + 1) \le F(n + 1, t).$$
  3. **Subcase $\gamma_x = 0$ and one of $t_0, t_1$ is $0$ (say $t_1 = 0$, $t_0 \le t$):** By Lemma `2comp`, $c(\mathcal{C}_1^x) \le 2$.
     - If $c(\mathcal{C}_1^x) \le 1$, then $c(\mathcal{C}) \le c(\mathcal{C}_0^x) + 1 \le F(n, t) + 1 \le F(n + 1, t)$ by `FBound_step_same`.
     - If $c(\mathcal{C}_1^x) = 2$, then $G(\mathcal{C}_1^x)$ is disconnected with $0 \le \Delta(\mathcal{C}_1^x) \le \Delta(\mathcal{D}_1^x, \mathcal{I}_0^x) = 0$, so by Lemma `fullshadow` of `arXiv:2611.37859v1`, $|d(\mathcal{C}_1^x)| \ge 1$. Pick $\{A, Q \setminus A\} \in d(\mathcal{C}_1^x)$ (so both $A \cup \{x\}$ and $(Q \setminus A) \cup \{x\}$ lie in $\mathcal{C}$). Because the injection of Lemma `othercomp` bounds each complementary pair $p = \{A, Q \setminus A\}$ of $2^Q$ individually and $\gamma_x = 0$, the bound is tight on $p$: at least one of $\{A, (Q \setminus A) \cup \{x\}\}$ or $\{Q \setminus A, A \cup \{x\}\}$ belongs to $d(\mathcal{C}) \subseteq \binom{\mathcal{C}}{2}$. Hence either $A \in \mathcal{C}_0^x$ (yielding the edge $A \subset A \cup \{x\}$ in $G(\mathcal{C})$) or $Q \setminus A \in \mathcal{C}_0^x$ (yielding the edge $Q \setminus A \subset (Q \setminus A) \cup \{x\}$ in $G(\mathcal{C})$). Either way, at least one of the 2 components of $G(\mathcal{C}_1^x)$ merges with a component of $G(\mathcal{C}_0^x)$, so at most $2 - 1 = 1$ component of $G(\mathcal{C})$ is disjoint from $\mathcal{C}_0^x$:
       $$c(\mathcal{C}) \le c(\mathcal{C}_0^x) + 1 \le F(n, t) + 1 \le F(n + 1, t)$$
       by `FBound_step_same`.

All algebraic properties of $g_{\mathrm{merge}}$ (`gMerge_subadd`, `gMerge_closed_form`) and all three transition inequalities (`FBound_step_same`, `FBound_step_split`, `FBound_step_gamma`) plus `FBound_exact_and_linear` are fully mechanized in Lean 4.36.0 (`0 Classical.choice`). $\square$

### 2.2 Proof of Theorems 2 & 3
Let $\mathcal{G} = \bigcup_{i=1}^k \mathcal{A}_i$ and $\mathcal{C} = \operatorname{con}(\mathcal{G}) = \mathcal{D}_{\mathcal{C}} \cap \mathcal{U}_{\mathcal{C}}$. As established in `arXiv:2611.37859v1` (Lemma `convexblock` and Section 3–4), $c(\mathcal{C}) = c(\mathcal{G}) \ge k$, $s(\mathcal{G}) = \emptyset$, and
$$2^{n-1} \ge |b(\mathcal{C})| \ge |\mathcal{G}| + \Delta(\mathcal{C}), \qquad \text{so } \Delta(\mathcal{C}) \le 2^{n-1} - \sum_{i=1}^k |\mathcal{A}_i|.$$
Setting $t := 2^{n-1} - \sum_{i=1}^k |\mathcal{A}_i|$ (with $t \ge 1$ for $k \ge 3$ by Theorem `Main`), Theorem 1 yields $k \le c(\mathcal{C}) \le F(n, t) \le t(n - 1) + 1$, immediately giving Theorem 2 (for $t = 1$: $k \le F(n, 1) = n$; in general $t \ge t_{\min}(n, k) \ge \lceil (k - 1)/(n - 1) \rceil$).

If moreover $\mathcal{A}_1, \dots, \mathcal{A}_k$ ($k \ge 4$) are non-degenerate, then for any $x \in [n]$ no two distinct families can both avoid $\mathcal{C}_0^x$ or both avoid $\mathcal{C}_1^x$ (`nondeg_at_most_one_avoids_slice`), so $c(\mathcal{C}_0^x) \ge k - 1 \ge 3$ and $c(\mathcal{C}_1^x) \ge k - 1 \ge 3$. By Lemma `2comp`, both $d_0 := \Delta(\mathcal{D}_0^x, \mathcal{I}_1^x) \ge 1$ and $d_1 := \Delta(\mathcal{D}_1^x, \mathcal{I}_0^x) \ge 1$, giving $\Delta(\mathcal{C}) \ge d_0 + d_1 \ge 2$ in 4 lines, and applying Theorem 1 on $2^Q$ ($|Q| = n - 1$) to both slices yields $k - 1 \le F(n - 1, d_0)$ and $k - 1 \le F(n - 1, d_1)$, hence $d_0, d_1 \ge t_{\min}(n - 1, k - 1)$ and Theorem 3 (`doubled_nondeg_deficit_corollary`). $\square$

### 2.3 Proof of Theorems 4 & 5
- **Singleton/Co-Singleton Exclusion:** If $\{x\} \in \mathcal{A}_1$ and $X \in \mathcal{A}_2, \bar{X} \in \mathcal{A}_3$, then either $x \in X$ (forcing $\{x\} \subseteq X$, contradicting incomparability of $\mathcal{A}_1, \mathcal{A}_2$) or $x \notin X$ (forcing $x \in \bar{X}$ and $\{x\} \subseteq \bar{X}$, contradicting incomparability of $\mathcal{A}_1, \mathcal{A}_3$). Dualizing gives $[n] \setminus \{x\} \notin \mathcal{A}_1$ (`singleton_cosingleton_exclusion`).
- **Small-$n$ exactness:** $n \le 3$ has no subsets with $2 \le |A| \le n - 2$; $n = 4$ forces all sets into $\binom{[4]}{2}$ of size $6 = 2^3 - 2$ (`n4_theorem3rd_sharp`); $n = 5$ restricts all sets to the 10 complementary pairs of sizes $\{2, 3\}$ and exhaustive branch-and-bound over all 72 symmetry-reduced witness triples proves $\max = 12 = 2^4 - 4$ for $k = 3$ and impossibility for $k \ge 4$ (`CHECK3`).
- **Parametric All-$n \ge 5$ Construction:** Every subset $S \subseteq [4 + q]$ splits uniquely as $(r, T)$ with $r \subseteq [4]$ and $T \subseteq Q$ classified into `TailKind` $\in \{\text{empty}, \text{mid}, \text{full}\}$. Since $T_1 \subseteq T_2$ implies `tailCanLe (kind T1) (kind T2) = true` and `kind (Q \ T) = compTail (kind T)`, the finite automaton check `checkAllNConstruction = true` (`all_n_ge_5_construction_valid`) proves uncomplementedness, pairwise incomparability, and non-degeneracy simultaneously for **all $q \ge 1$** ($n = 4 + q \ge 5$), while `all_n_ge_5_exact_cardinality` proves exact total size $2^{n-1} - 4$. $\square$

---

## 3. Machine-Verified Audit Summary

| Component | Command | Outcome |
|---|---|---|
| Python verifier (`python -W error`) | `python -W error src/verify_incomparable_deficit.py` | **`OVERALL: ALL PASS`**, `SHA256-16: b3422ead1bb86980`, 0 floats / 0 `float()` / 0 `ast.Div` |
| Lean 4.36.0 kernel (`-DwarningAsError=true`) | `lean -DwarningAsError=true lean/IncomparableDeficit.lean` | **`EXIT 0`**, **12/12 theorems**, `0 sorry`, `0 warnings`, **`0 Classical.choice`** |

---

## 4. Honest Scope & Remaining Open Frontier

1. **What is proved unconditionally:**
   - The complete exact component-deficit hierarchy $c(\mathcal{D} \cap \overline{\mathcal{I}}) \le F(n, \Delta)$ (via OEIS A003314), exact sharpness of $k \le n$ for $2^{n-1} - 1$, universal multi-family deficit $\lceil (k - 1)/(n - 1) \rceil$, doubled non-degenerate deficit $2\lceil (k - 2)/(n - 2) \rceil$ for $k \ge 4$, universal singleton/co-singleton exclusion, exact classification for $n \le 5$, and the uniform parametric all-$n \ge 5$ non-degenerate construction of size $2^{n-1} - 4$ with $|\mathcal{A}_2| = 4$.
2. **Open frontier problem highlighted for future sweeps:**
   - For $k = 3$ non-degenerate families at $n \ge 6$: we proved exact max $= 6 = 2^{3} - 2$ at $n = 4$, exact max $= 12 = 2^{4} - 4$ at $n = 5$, and exact max $= 2^{n-1} - 4$ across all $m = 4$ product liftings; determining whether $2^{n-1} - 4$ is the true unconditional maximum for **all** $n \ge 5$ (closing the remaining gap of 2 against Theorem 1.4's $2^{n-1} - 2$) remains an enticing open problem!
3. **Bridges to `lluiseriksson` repositories:**
   - Connects directly to extremal set theory / Sperner / cross-intersecting formalizations in Lluis Eriksson's hub (`erdos-sperner-certificates`, `openai-extremal-set-theory`, `derand-sunflower-moments-barrier-and-bch`), contributing a reusable constructive merge-sort convexity & parametric hypercube-lifting kernel in Lean 4.36.0.
