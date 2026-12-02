# Complete Proof of Conjecture 8.1 for $\ell = 3$ (and All Subdivided $K_{2,\ell}$ Bases) in 2-Connected Blocks (`arXiv:2612.00029`)

- **Target Paper:** Ahmed Alghafri & Audace A. V. Dossou-Olory, *"Graphs with a given number of cut vertices and the fewest connected induced subgraphs"*, `arXiv:2612.00029` (December 2026), Section 8.1, Section 8.3 (Conjecture 8.1), and Section 8.4 (Open Problem 3).
- **Contribution ID:** `#239` (`Sweep #260`, `OPP-2026-12-02-285`)
- **Verification Artifacts:**
  - Zero-float exact-$\mathbb{Z}$ Python verifier: `src/verify_two_connected_three_root_cis_sharp.py` (`OVERALL: ALL PASS`, SHA-256 `ca747c3e68b7fe620813897b0a55534eac8d17b44f883fb39015f5301c214ce7`).
  - Zero-dependency, zero-`Classical.choice` Lean 4.36.0 formalization: `lean/TwoConnectedThreeRootCISSharp.lean` (`20/20` theorems, `1/20` 0-axiom, `-DwarningAsError=true`, `LEAN_EXIT=0`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## 1. The Open Problem (Conjecture 8.1 of `arXiv:2612.00029`)

Let $N(B)_S$ denote the number of connected induced subgraphs of a 2-connected graph $B$ of order $k$ that contain a prescribed root subset $S \subseteq V(B)$ of size $|S| = \ell \ge 1$. Define the balanced triangular composition sum
$$\mu_\ell(m) = \min\Bigl\{\sum_{i=1}^\ell T(g_i) : g_i \ge 0,\ \sum_{i=1}^\ell g_i = m\Bigr\} = (\ell - \rho) T(q) + \rho T(q + 1), \qquad m = q\ell + \rho,\ 0 \le \rho < \ell,$$
where $T(x) = \binom{x+1}{2}$. **Conjecture 8.1** asserts that
$$N(B)_S \ge 1 + \mu_\ell(k - \ell)$$
for every 2-connected graph $B$ of order $k$ and every $S \subseteq V(B)$ with $|S| = \ell \ge 1$. Lemma 8.2 of `arXiv:2612.00029` established this only when (a) $\ell \ge k/2$, (b) $S$ lies on a common cycle of $B$ (in particular $\ell \le 2$), or (c) $k \le 9$ (by computer), noting that three vertices of a 2-connected graph need not lie on a common cycle (e.g. $K_{2,3}$).

## 2. Main Results

1. **Complete Proof of Conjecture 8.1 for $\ell = 3$ (ALL 2-Connected Graphs of Arbitrary Order $k \ge 3$):**
   - **Menger Cycle-or-Theta Base Dichotomy:** Given any 2-connected graph $B$ of order $k \ge 3$ and $S = \{s_1, s_2, s_3\}$, take a cycle $C \subseteq B$ through $s_1, s_2$. If $s_3 \notin V(C)$, by Menger's fan lemma there exist two internally disjoint paths $P_1, P_2$ from $s_3$ to $V(C)$ landing at distinct $u \ne v \in V(C)$. If $u, v$ lie on the same closed arc of $C$ between $s_1$ and $s_2$, rerouting yields a cycle $D \supseteq S$; otherwise $B_0 := C \cup P_1 \cup P_2$ is a **2-connected subdivided theta graph** $\Theta_3(a_1+b_1+2, a_2+b_2+2, a_3+b_3+2)$ containing all of $S$, with poles $u, v$ and $a_i, b_i \ge 0$ internal vertices on branch $i$ between $s_i$ and $u, v$.
   - **Exact Theta-Graph Formula & Universal Bound (`Theorems 7–8` in Lean):** Setting $d_i = T(a_i) + T(b_i)$ and $M = \sum_{i=1}^3 (a_i + b_i)$ ($|B_0| - 3 = M + 2$), decomposing connected sets over $\{u, v\}$ yields the exact identity
     $$N(B_0)_S = 1 + \prod_{i=1}^3 (a_i + 1) + \prod_{i=1}^3 (b_i + 1) + \sum_{i=1}^3 d_i + \sum_{1 \le i < j \le 3} d_i d_j.$$
     Since $6\mu_3(M+2) \le M^2 + 7M + 12$ while $12(N(B_0)_S - 1) \ge 3M^2 + 18M + 24$, we obtain
     $$N(B_0)_S \ge 1 + \mu_3(|B_0| - 3)$$
     for ALL $(a_1, b_1, a_2, b_2, a_3, b_3) \in \mathbb{N}^6$, with **strict inequality whenever $M \ge 1$** and **equality iff $M = 0$** ($B_0 \cong K_{2,3}$, $N = 3$).
   - **Whitney Ear-Decomposition Telescoping (`Theorems 12–16` in Lean):** Since $B_0$ is a 2-connected subgraph of $B$ containing $S$, $B$ admits an ear decomposition $B_0 \subset B_1 \subset \dots \subset B_q = B$ whose open ears have **zero inner vertices in $S$**. Each chord preserves $N_S$ and order; each open ear of $t \ge 1$ inner vertices satisfies
     $$2(t - 1)\max(m, 1) + (m + 1) + \binom{t - 1}{2} \ge \mu_\ell(m + t) - \mu_\ell(m)$$
     for all $\ell \ge 2, m \ge 0, t \ge 1$, with **strict inequality whenever $m \ge 1$**. Telescoping from $B_0$ to $B$ proves $N(B)_S \ge 1 + \mu_3(k - 3)$ for ALL 2-connected graphs of ALL orders $k \ge 3$.

2. **Exact Non-Cycle Equality Classification for $\ell = 3$ (`Theorems 8, 10, 14–16` in Lean):**
   - For **every $k \ge 6$**, if $S$ does NOT lie on a common cycle of $B$, then $N(B)_S > 1 + \mu_3(k - 3)$ **strictly** (either $M \ge 1$ at $B_0$, or $B_0 \cong K_{2,3}$ has $m_0 = 2 \ge 1$ and at least one open ear step is strict).
   - For **$k = 5$**, the **only** non-cycle-containing equality graphs are $K_{2,3}$ and $K_{2,3} + uv$ (both with $N_S = 3 = 1 + \mu_3(2)$; any edge inside $S$ creates a 5-cycle through $S$).

3. **Extension to All Subdivided $K_{2,\ell}$ Bases for $\ell \ge 3$ (`Theorems 3, 5, 9, 11` in Lean):**
   Because $\mu_\ell(m) \le \mu_3(m)$ for all $\ell \ge 3$ and $\prod_{i=1}^\ell(1+d_i) - \prod_{i=1}^\ell d_i \ge 1 + \sum d_i + \sum_{i<j} d_i d_j$, **every** 2-connected supergraph of a subdivided $K_{2,\ell}$ ($\ell \ge 3$) with one root per branch satisfies Conjecture 8.1, with strict inequality unless $M = 0$ and no open ear is added.

4. **Complete Section 8.1 Chain-Tie Classification (`Theorems 17–20` in Lean):**
   Formalizing the cleared increment identity of Lemma 2.13(a) yields:
   - **Zero $(a = 2, a = 3)$ ties** for all $c \ge 1, n - c \ge 5$;
   - **Exactly two $(a = 3, a = 4)$ ties in all of $\mathbb{N}^2$:** $(n, c) = (12, 6)$ ($N = 141$) and $(n, c) = (14, 7)$ ($N = 216$);
   - **Exact $a \ge 4$ tie law:** $N(\mathrm{Ch}(a+1, c, b-1)) = N(\mathrm{Ch}(a, c, b)) \iff a(b - 1) = 2(c + 1)$, reproducing all 8 first ties of Section 8.1 and the first strict two-cycle winner $\mathrm{Ch}(4, 7, 4)$ ($N = 160 < 161 < 171$) at $(13, 7)$.

## 3. Verification Summary

- **Python zero-float audit (`python -W error`):** `298` $\ell=3$ + `9` $\ell \in \{4,5\}$ subdivided $K_{2,\ell}$ bitmask enumerations (`100%` exact match with closed formula), all `16` supergraphs of $K_{2,3}$ at $k=5$, `180` random 2-connected graphs on $k \in [6..12]$ (`50` non-cycle strictly $> 1+\mu_3$), `5115` ear-step grid pairs (`4350` strict for $\ell \ge 3, m \ge 2$), and all `12` chain ties for $n \le 35$.
- **Lean 4.36.0 (`-DwarningAsError=true`):** `20/20` theorems (`1/20` 0-axiom), `LEAN_EXIT=0` (`9.32s`), `0 sorry`, `0 warnings`, `0 Classical.choice`.
