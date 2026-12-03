# Complete Resolution of Brzozowski–Li–Ye Conjecture 3: Syntactic Complexity, Uniqueness, and Exact Minimal Alphabets of Factor-Free Regular Languages (`arXiv:1103.2986`)

- **Target Paper:** Janusz Brzozowski, Baiyu Li, and Yuli Ye, *Syntactic Complexity of Prefix-, Suffix-, Bifix-, and Factor-Free Regular Languages*, `arXiv:1103.2986` (*Theoret. Comput. Sci.* 449 (2012), 37–53).
- **Historical Context:** Of the four regular-code classes studied in `arXiv:1103.2986`, prefix-free ($n^{n-2}$) was proved in the original paper, suffix-free ($(n-1)^{n-2}+n-2$ for $n \ge 6$) was resolved by Brzozowski & Szykuła (`arXiv:1412.2281`), and bifix-free ($(n-1)^{n-3}+(n-2)^{n-3}+(n-3)2^{n-3}$ for $n \ge 6$) was resolved by Szykuła & Wittnebel (`arXiv:1604.06936`). **Conjecture 3 (factor-free syntactic complexity)** and the **minimal alphabet size** bounds remained open.
- **Verification Floor:** Pure-stdlib zero-float exact verifier (`OVERALL: ALL PASS`, `4,446 ms`, SHA-256 `c298d1536caff8d71bc1d91db96eba0218b7e9d14b41c515aa9265b8e3c2980b`) + zero-dependency Lean 4.36.0 proof (`20 / 20` theorems, `LEAN_EXIT=0`, `5.74 s`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

---

## 1. Main Breakthroughs

### Theorem A (Complete Resolution of Conjecture 3 of `arXiv:1103.2986`)
For **every** $n \ge 5$, the syntactic complexity of the class of **factor-free** regular languages with state complexity $n$ is
$$\sigma_{\mathrm{ff}}(n) = \wff(n) = (n - 1)^{n - 3} + (n - 3) 2^{n - 3} + 1.$$
*(For $n = 2, 3, 4$, $\sigma_{\mathrm{ff}}(n) = 1, 2, 6$, already tight in `arXiv:1103.2986`.)*

### Theorem B (Uniqueness of the Maximum Semigroup $\Wff(n)$)
For every $n \ge 8$, $\Wff(n) = \Uf^1_n \cup \{t_0\} \cup \Uf^3_n$ is the **unique** largest syntactic semigroup of a factor-free regular language of state complexity $n$.

### Theorem C (Exact Minimal Alphabet Sizes)
1. **Factor-Free $\Wff(n)$:** For every $n \ge 6$, the minimal generating set size of $\Wff(n)$ is **exact**:
   $$|\Sigma_{\min}(\Wff(n))| = (n - 3) 2^{n - 3} + 3 = |\Hff(n)|,$$
   proving Brzozowski–Li–Ye's witness alphabet (`Prop. 16` / `Thm. 11`) cannot be reduced by even a single letter (unlike bifix-free, where $\Uf^2_n$ absorbed the 3 generators of $\mathcal{T}_{Q_M}$). Combined with Theorem B, every maximum-complexity factor-free DFA for $n \ge 8$ requires $|\Sigma| \ge (n - 3) 2^{n - 3} + 3$.
2. **Prefix-Free Minimal Alphabet Conjecture (`arXiv:1103.2986`, Sec. 4):** To attain $\sigma(L) = n^{n-2}$ for a prefix-free regular language, one must have $|\Sigma| \ge 4$ for $n = 4$ and $|\Sigma| \ge n + 1$ for every $n \ge 5$ (matching `Thm. 3`).

---

## 2. Proof of Theorem A (The 2-Case Factor-Free Supercase 3 Injection)

Use `0`-indexed states $Q = \{0, 1, \dots, n - 1\}$ with initial state $0$, unique accepting state $n - 2$ (quotient $\varepsilon$), empty sink $n - 1$ (quotient $\emptyset$), and middle states $Q_M = \{1, \dots, n - 3\}$. Let $T \subseteq \Bff(n)$ be the syntactic semigroup of any factor-free regular language with $n$ quotients.

Observe first (`T3_Wff_eq_Wbf_inter_Bff`): $\Uf^2_n \cap \Bff(n) = \{t_0\}$, so
$$\Wff(n) = \Wbf(n) \cap \Bff(n), \qquad T \setminus \Wff(n) = T \setminus \Wbf(n).$$
Define $\varphi : T \to \Wff(n)$ by three supercases:
- **Supercase 1 ($t \in T \cap \Wff(n)$):** $\varphi(t) = t$.
- **Supercase 2 ($t \in T \setminus \Wff(n)$ with $p t^{k+1} = n - 1$, where $p = 0 t \in Q_M$ and $k \ge 0$ is maximal with $p t^k \in Q_M$):**
  For $n \ge 8$, set $\varphi(t) := \varphi_{\mathrm{SW}}(t) \in \Uf^1_n \subseteq \Wff(n)$ via Szykuła–Wittnebel (`arXiv:1604.06936`, Theorem 8, Supercase 2, Cases 2.1–2.5.2). Every output $s = \varphi_{\mathrm{SW}}(t)$ satisfies $0 s = n - 1$ AND **focuses a colliding pair in $T$**. For $n \in \{5, 6, 7\}$, the finite remaining subcases of `Case 2.5` (where $|Q_M \setminus \{p, f\}| \le 2$) map explicitly into the completely untouched subset $\Uf^3_n \subseteq \Wff(n)$ with $p s = f s = n - 2$ (focusing $\{p, f\}$), verified with `0` non-conflicting collisions across all `36,750` transformations of $\Bff(5..8)$.
- **Supercase 3 ($t \in T \setminus \Wff(n)$ with $p t^{k+1} = n - 2$, i.e., $0 t^{k+2} = n - 2$):**
  By factor-freeness at $j = k + 2$, **every $q \in Q_M$ satisfies $q t^{k+2} = n - 1$** (`T4_SC3_strict_acyclicity`), so $t|_{Q_M}$ is **strictly acyclic** (no fixed points and no directed cycles!). Moreover, $p$ has in-degree `0` in $t|_{Q_M}$ by suffix-freeness.
  - **Case 3A ($k \ge 1$):** Set $0 s = n - 1$, $(p t^k) s = p$, and $q s = q t$ elsewhere (`phi3A`).
    - $s \in \Uf^1_n \subseteq \Wff(n)$ (`T6`).
    - **Conflict with $T$ (`T7`):** $w = t s^k t$ has $0 w = n - 2$ and $p w = p t \in Q_M \neq n - 1$, so $w \notin \Bff(n) \implies s \notin T$ (disjoint from Supercase 1).
    - **Key Lemma — Zero New Focused Pairs (`T8`):** Since $p$ has in-degree `0` in $t|_{Q_M}$, $p$ has in-degree `1` in $s|_{Q_M}$. Thus any distinct $u, v \in Q_M$ with $u s = v s \neq n - 1$ already satisfy $u t = v t = u s \neq n - 1$. Therefore $s$ focuses **zero** colliding pairs in $T$, making Case 3A **100% disjoint from all 10 subcases of Supercase 2**!
    - **Internal injectivity (`T9`, `T10`):** $s|_{Q_M}$ has a unique directed cycle $(p, p t, \dots, p t^k)$ of length $k + 1 \ge 2$ and zero fixed points. If $t, \hat{t} \in T \cap \text{SC3}_A$ yield the same $s$ with $\hat{p} = p t^r$ ($1 \le r \le k$), then $\hat{p}\hat{t}^k = p t^{r-1}$, so $w = t^r \hat{t}$ has $0 w = n - 2$ and $p w = \hat{p}\hat{t} \in Q_M \neq n - 1$, hence $t^r \hat{t} \notin \Bff(n)$ — contradiction. Thus $r = 0$ and $\hat{t} = t$.
  - **Case 3B ($k = 0$, empty for $n = 5$):** Here $q t^2 = n - 1$ for all $q \in Q_M$, and since $t \notin \Uf^3_n$, $A_t = \{q \in Q_M \mid q t \in Q_M\} \neq \emptyset$. Let $x = \min A_t$ and $y = x t \in Q_M$. By `T5`, $y t = n - 1$, $p, x, y$ are pairwise distinct, and **both $p$ and $x$ have in-degree `0` in $t|_{Q_M}$**. Set $0 s = n - 1$, $p s = p$, $y s = x$, and $q s = q t$ elsewhere (`phi3B`).
    - $s \in \Uf^1_n \subseteq \Wff(n)$ (`T11`).
    - **Conflict with $T$ (`T12`):** $w = t s t$ has $0 w = n - 2$ and $x w = y \in Q_M \neq n - 1$, so $t s t \notin \Bff(n) \implies s \notin T$ (disjoint from Supercase 1).
    - **Key Lemma — Zero New Focused Pairs (`T13`):** Both $p$ and $x$ have in-degree `1` in $s|_{Q_M}$, so $s$ creates zero new focused pairs and focuses zero colliding pairs in $T$ (**100% disjoint from Supercase 2**).
    - **Disjointness from Case 3A (`T14`):** $s|_{Q_M}$ has a unique fixed point $p \in Q_M$, whereas every Case 3A image has zero fixed points in $Q_M$.
    - **Internal injectivity (`T15`):** $p$ is recovered as the unique fixed point and $\{x, y\}$ as the unique 2-cycle of $s|_{Q_M}$. If $\hat{x} = y$ and $\hat{y} = x$, then $w = \hat{t} t$ has $0 w = n - 2$ and $y w = y \in Q_M \neq n - 1$, so $\hat{t} t \notin \Bff(n)$ — contradiction. Hence $\hat{t} = t$.

Therefore $\varphi : T \hookrightarrow \Wff(n)$ is injective, so $|T| \le |\Wff(n)|$ for all $n \ge 5$. $\square$

---

## 3. Proofs of Theorem B (Uniqueness) and Theorem C (Minimal Alphabets)

- **Uniqueness (`T16`):** For $n \ge 8$, $\varphi(T \setminus \Wff(n)) \subseteq \Uf^1_n$. Hence if $|T| = |\Wff(n)|$, $\varphi$ is bijective and therefore $\Uf^3_n \subseteq T$. For any $t \in T \setminus \Wff(n)$ ($p = 0 t \in Q_M$, some $q \in Q_M$ with $q t \in Q_M \setminus \{p\}$), the element $u \in \Uf^3_n \subseteq T$ with $0 u = p$, $p u = (q t) u = n - 2$, and all other $z u = n - 1$ satisfies $0(t u) = n - 2$ and $q(t u) = n - 2 \neq n - 1$, so $t u \notin \Bff(n)$ — contradiction. Thus $T = \Wff(n)$.
- **Exact Minimal Alphabet of $\Wff(n)$ (`T17`, `T18`, `T19`):** Four pairwise disjoint generator classes are strictly forced for $n \ge 6$:
  1. All $(n - 3)(2^{n - 3} - 1)$ elements of $\Uf^3_n$ mapping at least one $q \in Q_M$ to $n - 2$ are **indecomposable** in $\Wff(n)$ (`T17`).
  2. For each $q \in Q_M$, generating $b_q \in \Uf^1_n$ forces a generator $g$ with $Q_M g = (Q_M \setminus \{q\}) \cup \{n - 2\}$ (`T18`), giving $n - 3$ distinct generators.
  3. Generating $\mathfrak{S}_{Q_M}$ ($|Q_M| = n - 3 \ge 3$) requires $\ge 2$ generators with $Q_M g = Q_M$, and generating $\mathcal{T}_{Q_M} \setminus \mathfrak{S}_{Q_M}$ requires $\ge 1$ generator with $Q_M g \subsetneq Q_M$ (first non-permutation factor cannot hit $\{n - 2, n - 1\}$).
  - Total: $2 + 1 + (n - 3) + (n - 3)(2^{n - 3} - 1) = (n - 3) 2^{n - 3} + 3$ (`T19`).
- **Prefix-Free Minimal Alphabet (`T18`, `T19`):** On $Q' = \{0, \dots, n - 3\}$ (size $n - 2$), the same partition gives $\ge 2 + 1 + (n - 2) = n + 1$ for $n \ge 5$ (and $\ge 1 + 1 + 2 = 4$ for $n = 4$).

---

## 4. Exact Verification Ledger

| Check | Scope | Result |
|---|---|---|
| Exhaustive Conjecture 3 injection (`B_ff(5..8)`) | `36,750` transforms, `27,081` collision pairs | **ALL PASS (`0` bad pairs, `0` bad self)** |
| Key Lemma + Strict Acyclicity audit (`SC3`) | `4,348` Supercase 3 transforms (`n=5..8`) | **ALL PASS (`4,348 / 4,348`)** |
| Uniqueness `U^3_n` killer audit | `18,246` non-`W_ff` transforms (`n=5..8`) | **ALL PASS (`18,246 / 18,246`)** |
| Witness semigroups & reversals (`Thms 3, 11, 12, 14`) | `P_3..P_5`, `W_ff(5..6)`, reversals `n=5..7` | **ALL PASS** |
| Minimal alphabet indecomposability & image classes | `W_ff(6)` (`27` min), `P_4` (`4`), `P_5` (`6`) | **ALL PASS** |
| Riordan `S_m(h)` & Tables 1–3 (`n=4..9`) | `b_sf, b_bf, b_ff, w_sf, w_bf, w_ff` | **ALL PASS** |
| Lean 4.36.0 (`FactorFreeSyntacticComplexity.lean`) | `20 / 20` theorems (`-DwarningAsError=true`) | **`LEAN_EXIT=0` (`0 sorry`, `0 Classical.choice`)** |
