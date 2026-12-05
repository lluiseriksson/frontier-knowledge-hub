# Cycle #504 — Incompatibility and the Existential Theory of the $K$-Degrees (`arXiv:2611.38265`)

- **Paper:** *Incompatibility and the existential theory of the $K$-degrees* (`arXiv:2611.38265`)
- **Author:** Yongge Wang (UNC Charlotte)
- **Target Theorems & Proofs Verified:**
  1. **Joint dips (`thm:basic`, `cor:MY`):**
     For any upper bound $w \ge_K x, y$ and $N = w_m \in [2^m, 2^{m+1})$, $K(x \rest N, y \rest N) \le 2N - 2m + K(w \rest m) + O(1) \le 2N - m + K(m) + O(1)$, immediately yielding Miller–Yu ($x \oplus y$ random $\implies x \bot y$).
  2. **Gauge Cover Lemma & Slack (`def:gauge`, `lem:cover`, `lem:slack`):**
     - Any gauge $g(n) \le n$ with $\sum 2^{-g(n)} = \infty$ decomposes into blocks $I_i = [n_i, n_{i+1})$ whose dyadic intervals $A_n = \{\sigma \in 2^n : \alpha_n \le 0.\sigma < \alpha_{n+1}\}$ ($\alpha_{n+1} = \min(1, \alpha_n + 2^{-g(n)})$) form a **partition** of $[0, 1)$, guaranteeing a **unique** $N \in I_i$ with $u \rest N \in A_N$ for every infinite binary sequence $u \in 2^\omega$.
     - Slack lemma weights $S_n = 1 + \sum_{k<n} 2^{-h(k)}$, $\ell(n) = \lceil \log_2 S_n \rceil$, $g(n) = h(n) + \ell(n) + 1$ keep $B = \{g = \infty\}$ summable ($< 4(n+1)2^{-n}$) while $\sum_{n \notin B} 2^{-g(n)} = \infty$.
  3. **Overwritten Random Reals & Non-Definability of Randomness (`thm:dich`, `cor:J`):**
     When $R \oplus Y$ is random and $F$ computable with counting function $f$, $R_F \le_K Y$ iff $\sum 2^{-f(n)} < \infty$ and $R_F \bot Y$ iff $\sum 2^{-f(n)} = \infty$; hence $F = \{2^k\}$ shows $J(x) \equiv \exists y (x \bot y)$ holds for non-random $R_F$.
  4. **Stage-Mask Embeddings of Finite Compatibility Structures (`thm:masks`, `cor:fin`):**
     Every finite compatibility structure $(P, \le, \bot)$ obeying `(C1)` ($a \le b \implies \neg(a \bot b)$) and `(C2)` ($a \bot b \land a \le a' \implies a' \bot b$) embeds isomorphically into $(\mathcal{D}_K, \le_K, \bot)$ via 2-source masks $M_a : \mathbb{N} \to \{0, 1, 2\}$, proving decidability of the existential theory of $(\mathcal{D}_K, \le, \bot)$.

## Verification Artifacts
- Pure-stdlib exact dyadic/rational & finite compatibility-structure verifier: [verify_k_degrees_incompatibility.py](verify_k_degrees_incompatibility.py)
- Zero-axiom Lean 4.36.0 proof (`20` theorems covering full compatibility-structure mask isomorphism & `lem:cover` interval disjointness): [KDegreesIncompatibility.lean](KDegreesIncompatibility.lean)
