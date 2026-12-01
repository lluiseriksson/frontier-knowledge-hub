# Whole-Group Conjugation Diameter $\Delta(\mathrm{GL}_n(\mathbb{F}_q))$, CRT Coprime-Part Splitting, and Exact $\Delta - \Delta_1 = n$ Separation

- **Author:** Lluis Eriksson (`editor@airr.science`)
- **Date:** 2026-12-01
- **License:** CC-BY-4.0 (this note); MIT (code & Lean 4 formalization)
- **Target Paper:** Juliet Cooke, *Conjugation Diameters and Covering Numbers within the General Linear Family over Arbitrary Fields. I.* ([`arXiv:2611.41032`](https://arxiv.org/abs/2611.41032))
- **Open Direction Addressed:** Part II open problem explicitly stated in §1 (lines 438–443) and §6 (`Proposition prop-comparison-gl`) of `arXiv:2611.41032`: determining the finite-field whole-group conjugation diameters $\Delta(\mathrm{GL}_n(\mathbb{F}_q))$ and $\Delta_1(\mathrm{GL}_n(\mathbb{F}_q))$ for $n \ge 3$, where determinant progression in $\mathbb{F}_q^\times$ interacts with determinant-fibre covering.

---

## Summary of New Results

In Part I (`arXiv:2611.41032`), Cooke establishes for every field $F$ and $n \ge 3$ that
$$\Delta(\mathrm{SL}_n(F)) = \Delta_1(\mathrm{SL}_n(F)) = \operatorname{cn}_{\mathrm{ab}}(\mathrm{GL}_n(F)) = n + [\mu_n(F) \neq \{1\}],$$
proves the complete rank-one product criterion (`Theorem thm-prescribed-rank-one`), shows that $\Delta(\mathrm{GL}_n(F))$ and $\Delta_1(\mathrm{GL}_n(F))$ are finite iff $F$ is finite (`Proposition prop-comparison-gl`), and defers the whole-group finite-field diameters of $\mathrm{GL}_n(\mathbb{F}_q)$ to Part II.

Combining Cooke's Part I determinant-fibre covering theorem (`thm-gl-fibre-covering`) and rank-one criterion (`thm-prescribed-rank-one`) with an elementary involution-counting Cayley diameter theorem and Chinese Remainder Theorem (CRT) central/noncentral seed decoupling, we prove four unconditional results for all $n \ge 3$ and all prime powers $q \ge 2$:

### 1. Universal Whole-Group Upper Bound via Involution-Counting Cyclic Cayley Diameter
- **Lemma 1.1 (Constructive Involution-Counting Cyclic Cayley Bound):** For every $m \ge 1$ and every generating subset $D \subseteq \mathbb{Z}/m\mathbb{Z}$,
  $$\operatorname{diam}\bigl(\mathrm{Cay}(\mathbb{Z}/m\mathbb{Z},\, D \cup -D)\bigr) \le \Bigl\lfloor \frac{m}{2} \Bigr\rfloor.$$
  *Proof sketch:* Each symmetric shell $B_{i+1} \setminus B_i$ ($B_0 = \{0\}$) is invariant under $x \mapsto -x$, hence has even cardinality $\ge 2$ unless it contains the unique nonzero involution $m/2$ of $\mathbb{Z}/m\mathbb{Z}$ (which exists only when $m$ is even and can enter at most one shell). Thus if $B_{\lfloor m/2 \rfloor} \neq \mathbb{Z}/m\mathbb{Z}$, then $|B_{\lfloor m/2 \rfloor}| \ge 1 + 2(\lfloor m/2 \rfloor - [2 \mid m]) + [2 \mid m] = m$, contradiction.
- **Theorem 1.2 (Universal $\mathrm{GL}_n(\mathbb{F}_q)$ Whole-Group Upper Bound):** For every $n \ge 3$ and prime power $q \ge 2$,
  $$\Delta(\mathrm{GL}_n(\mathbb{F}_q)) \le \Bigl\lfloor \frac{q-1}{2} \Bigr\rfloor + n + [\gcd(n, q-1) > 1].$$
  *Proof:* Any finite normally generating set $S \subset \mathrm{GL}_n(\mathbb{F}_q)$ contains a noncentral seed $g$ and satisfies $\langle \det(S) \rangle = \mathbb{F}_q^\times \cong \mathbb{Z}/(q-1)\mathbb{Z}$. Let $k = n + [\gcd(n,q-1)>1] = \operatorname{cn}_{\mathrm{ab}}(\mathrm{GL}_n(\mathbb{F}_q))$. For any $X \in \mathrm{GL}_n(\mathbb{F}_q)$, Lemma 1.1 produces a word $W$ in $S \cup S^{-1}$ of length $\le \lfloor(q-1)/2\rfloor$ with $\det(W) = \det(X)\det(g)^{-k}$; then $W^{-1}X \in \mathcal{D}(\det(g)^k) = C_g^k$, giving $\ell_S(X) \le \lfloor(q-1)/2\rfloor + k$.

### 2. Exact Resolution of $\Delta(\mathrm{GL}_n(\mathbb{F}_q))$ for All Coprime Pairs $\gcd(n, q-1) = 1$, and CRT Coprime-Part Lower Bound for $\gcd(n, q-1) > 1$
Write $q - 1 = m_{\perp} \cdot m_{\parallel}$ where $m_{\perp} = \max\{t \mid q-1 : \gcd(t, n) = 1\}$ is the coprime-to-$n$ part of $q - 1$ and every prime divisor of $m_{\parallel}$ divides $n$ (so $\gcd(m_{\perp}, m_{\parallel}) = 1$). Let $\zeta$ be a primitive root of $\mathbb{F}_q^\times$, and define the 2-seed normally generating set
$$S_{n,q} = \bigl\{\,\zeta^{m_{\parallel}} I_n,\; A\,\bigr\}, \qquad A = \begin{cases} T \text{ (transvection)} & \text{if } m_{\parallel} = 1,\\ D_{\zeta^{m_{\perp}}} = \operatorname{diag}(\zeta^{m_{\perp}}, 1, \dots, 1) & \text{if } m_{\parallel} > 1. \end{cases}$$
In any word $W$ in $S_{n,q} \cup S_{n,q}^{-1}$ using $c$ central letters (net exponent $s$) and $t$ noncentral letters (net exponent $u_{\mathrm{net}}$), we have $\det(W) = \zeta^{n m_{\parallel} s + m_{\perp} u_{\mathrm{net}}}$, so $\det(W) \bmod m_{\perp}$ **uniquely determines** $s \bmod m_{\perp}$, which in turn **uniquely determines** the total scalar origin $a = \zeta^{s m_{\parallel}} \in \mathbb{F}_q^\times$. Taking target $X = \zeta^{r m_{\parallel}} Y$ with $r = \lfloor m_{\perp}/2 \rfloor$ and the universal companion matrix $Y = C(x^n - (-1)^n u x + (-1)^n u)$ ($u = 1$ if $m_{\parallel} = 1$, $u = \zeta^{m_{\perp}}$ if $m_{\parallel} > 1$) — which satisfies $\det(Y) = u$ and $\det(I - Y) = 1 \neq 0$ over **every** commutative ring, hence $\operatorname{rank}(Y - I) = n$:
- The central letter count obeys $c \ge \lfloor m_{\perp}/2 \rfloor$;
- The noncentral letter count obeys $t \ge \operatorname{rank}(a^{-1} X - I) = n$, and when $2 \mid m_{\parallel}$ and $2 \mid n$, the $\mathbb{Z}/m_{\parallel}\mathbb{Z}$-component of $\det(X)$ forces $t \equiv u_{\mathrm{net}} \equiv 1 \pmod 2$, upgrading $t \ge n$ to $t \ge n + 1$.

- **Theorem 2.1 (Exact Whole-Group Diameter for All Coprime Pairs $\gcd(n, q-1) = 1$):** For every $n \ge 3$ and prime power $q \ge 2$ with $\gcd(n, q-1) = 1$,
  $$\Delta(\mathrm{GL}_n(\mathbb{F}_q)) = \Bigl\lfloor \frac{q-1}{2} \Bigr\rfloor + n.$$
- **Theorem 2.2 (Universal CRT Lower Bound for $\gcd(n, q-1) > 1$):** For every $n \ge 3$ and prime power $q \ge 3$,
  $$\Delta(\mathrm{GL}_n(\mathbb{F}_q)) \ge \max\!\Bigl(\Bigl\lfloor \frac{q-1}{2} \Bigr\rfloor,\; \Bigl\lfloor \frac{m_{\perp}}{2} \Bigr\rfloor + n + [2 \mid m_{\parallel} \text{ and } 2 \mid n]\Bigr).$$
  This strictly beats $\max(\lfloor(q-1)/2\rfloor, n+2)$ on an infinite family of non-coprime pairs (e.g., $(n,q) = (4,11) \ge 7$, $(6,11) \ge 9$, $(6,23) \ge 12$, $(8,11) \ge 11$, $(10,23) \ge 16$).

### 3. Exact Large-Field Single-Seed Diameter $\Delta_1(\mathrm{GL}_n(\mathbb{F}_q))$ and Exact $\Delta - \Delta_1 = n$ Separation
- **Theorem 3.1 (Two-Sided Single-Seed Bound & Exact Large-Field Formula):** For every $n \ge 3$ and prime power $q \ge 3$, letting $k = n + [\gcd(n, q-1) > 1]$,
  $$\Bigl\lfloor \frac{q-1}{2} \Bigr\rfloor \;\le\; \Delta_1(\mathrm{GL}_n(\mathbb{F}_q)) \;\le\; \max\!\Bigl(\Bigl\lfloor \frac{q-1}{2} \Bigr\rfloor,\; 2k\Bigr).$$
  *Proof:* For any single normally generating seed $g$ ($\det(g) = d$ primitive), write $\det(X) = d^e$ with $|e| \le \lfloor(q-1)/2\rfloor$. If $|e| \ge k$, then $C_g^e = \mathcal{D}(d^e)$ (or $(C_g^{-1})^{-e} = \mathcal{D}(d^e)$) covers $X$ in $|e| \le \lfloor(q-1)/2\rfloor$ letters! If $|e| < k$, then $C_g^k (C_g^{-1})^{k-e}$ (for $e \ge 0$) or $(C_g^{-1})^k C_g^{k+e}$ (for $e < 0$) covers $\mathcal{D}(d^e)$ in $2k - |e| \le 2k$ letters.
- **Corollary 3.2 (Exact Arbitrarily Large Separation $\Delta - \Delta_1 = n$):** Whenever $\lfloor(q-1)/2\rfloor \ge 2k$, we have $\Delta_1(\mathrm{GL}_n(\mathbb{F}_q)) = \lfloor(q-1)/2\rfloor$ **exactly**. In particular, for every $n \ge 3$ and prime power $q$ with $\gcd(n, q-1) = 1$ and $\lfloor(q-1)/2\rfloor \ge 2n$ (first attained at $(n, q) = (3, 17)$: $\Delta_1 = 8, \Delta = 11$),
  $$\Delta(\mathrm{GL}_n(\mathbb{F}_q)) - \Delta_1(\mathrm{GL}_n(\mathbb{F}_q)) = n,$$
  contrasting sharply with $\mathrm{SL}_n(F)$, where $\Delta(\mathrm{SL}_n(F)) = \Delta_1(\mathrm{SL}_n(F))$ universally (`Proposition prop-comparison-sl(i)`).

### 4. Exact Parity + Scalar-Boundary Lower Bound $\Delta_1(\mathrm{GL}_n(\mathbb{F}_q)) \ge n + 2$
- **Theorem 4.1:** For the primitive rank-1 dilation $D_\zeta = \operatorname{diag}(\zeta, 1, \dots, 1)$ over any odd prime power $q$:
  - If $n \ge 4$ is even and $q \ge 5$, target $X = \zeta^2 I_n$ has $\operatorname{rank}(X - I) = n$ and scalar action $\zeta^2 \notin \{\zeta, \zeta^{-1}\}$ (ruling out length $n$ by `thm-prescribed-rank-one`(i)), while $\det(X) = \zeta^{2n}$ has even exponent mod $q - 1$ (ruling out odd length $n + 1$), forcing $\ell_{\{D_\zeta\}}(X) \ge n + 2$.
  - If $n \ge 3$ is odd and $q \ge 7$, target $X = \zeta^3 I_n$ similarly has $\zeta^3 \notin \{\zeta, \zeta^{-1}\}$ and odd exponent $3n \equiv n \pmod 2$, ruling out lengths $n$ and $n+1$ and forcing $\ell_{\{D_\zeta\}}(X) \ge n + 2$.
  Hence $\Delta_1(\mathrm{GL}_n(\mathbb{F}_q)) \ge n + 2$ for all such $(n, q)$, strictly exceeding $\Delta(\mathrm{SL}_n(\mathbb{F}_q)) = n + [\gcd(n,q-1)>1]$ even when $\gcd(n, q-1) = 1$ (e.g., $(n, q) = (3, 9), (5, 7), (5, 9), (5, 13)$).

---

## Honest Scope & Attribution

- All Part I theorems (`thm-sl-diameter`, `thm-gl-fibre-covering`, `thm-prescribed-rank-one`, `prop-comparison-sl`, `prop-comparison-gl`) belong to Juliet Cooke (`arXiv:2611.41032`).
- Dimension-two $\mathrm{SL}_2(F)$ finite/algebraically-closed results (including the $q = 5$ sporadic anomaly noted in Knüppel–Nielsen 2006) are credited in `arXiv:2611.41032` to Shaun Isherwood (2026) and are intentionally left outside our claims.
- For non-coprime pairs $\gcd(n, q-1) > 1$, determining whether $\Delta(\mathrm{GL}_n(\mathbb{F}_q))$ equals our lower bound or lies strictly between Theorem 2.2 and Theorem 1.2 remains an open finite-field arithmetic optimization problem for Cooke's Part II.

---

## Verification Artifacts

1. **Zero-Float Exact Python Verifier:** [`src/verify_gln_fq_conjugation_diameters.py`](src/verify_gln_fq_conjugation_diameters.py) — pure stdlib (`AST 0/0/0`), exhaustively verifies Lemma 1.1 over all $m = 2..30$, the universal Bareiss integer determinant identities $\det(Y) = u, \det(I - Y) = 1$ for $n = 3..10$, exact rank-1 + central 2-seed diameters across all $(n, q) \in \{3..6\} \times \{3,4,5,7,8,9,11,13,16\}$, the CRT lower-bound wins for $\gcd(n, q-1) > 1$, exact single-seed $\Delta_1$ and $\Delta - \Delta_1 = n$ separation, and Theorem 4.1's $n+2$ parity+scalar-boundary jumps.
2. **Lean 4.36.0 Formalization:** [`lean/GlnFqConjugationDiameters.lean`](lean/GlnFqConjugationDiameters.lean) — zero Mathlib, `0 sorry`, `0 warnings`, `0 Classical.choice`, `#print axioms` on every headline theorem, proving Lemma 1.1 (`cyclic_involution_unique` & `cyclic_cayley_shell_bound`), Theorem 1.2 + 2.1 (`gln_whole_group_exact_coprime`), Theorem 2.2 (`gln_crt_coprime_part_lower_bound`), Theorem 3.1 + Cor 3.2 (`gln_single_seed_exact_large_q` & `gln_multi_minus_single_exact_gap`), Theorem 4.1 (`gln_rank1_scalar_parity_jump`), plus an axiom-free (`[]`) finite kernel certificate of the $\mathrm{GL}_3(\mathbb{F}_3)$ witness attaining $\Delta(\mathrm{GL}_3(\mathbb{F}_3)) = 4$.
