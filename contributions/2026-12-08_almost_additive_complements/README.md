# Almost Additive Complements & Multidimensional Sieve Cancellation (`arXiv:2612.11137`)

- **Paper:** *Almost additive complements and cancellation between divisor sums of adjacent dimensions* — Yuchen Ding, Huixi Li, Zihan Zhang (`math.NT`, `math.CO`).
- **Core results verified:**
  1. **Resolution of Ruzsa's Conjecture 1 (`Theorem 1.1`, `Corollary 1.1`):** For any fixed $C > 0$, $A \in \mathbb N$, and up to $m \le C \log X$ primitive linear forms $\ell_i(n) = a_i n + b_i$ ($\gcd(a_i, b_i) = 1$, $1 \le a_i \le A$), a positive proportion $\ge \delta X$ of $n \in (X/2, X]$ simultaneously avoid $\mathcal P$. Consequently every almost additive complement $\mathcal B$ of the primes satisfies $B(X)/\log X \to \infty$.
  2. **Sums of two squares & double-sided prime gaps (`Theorem 1.2`, `Theorem 1.3`, `Corollary 1.2`):** For $\mathcal S_2 = \{u^2+v^2 > 0\}$, any almost complement obeys $B(X)/\sqrt{\log X} \to \infty$; a positive proportion of primes satisfy both $p_n - p_{n-1} > C \log p_n$ and $p_{n+1} - p_n > C \log p_n$, proving positive lower density for Erdős–Prachar chains $\frac{p_{n-1}}{n-1} < \frac{p_n}{n} < \frac{p_{n+1}}{n+1}$.
  3. **Adjacent-dimension Möbius sieve cancellation (`Section 1` & finite models):** Exact CRT prime-covering witnesses forcing composite outputs for families of primitive linear forms, nonnegative squared weight $Z(n)^2 \ge 0$, Brahmagupta–Fibonacci closure of $\mathcal S_2$, and prime ratio cross-multiplications.
- **Artifacts:**
  - Zero-float exact sieve, CRT & Erdős–Prachar ratio verifier: [verify_almost_additive_complements.py](./verify_almost_additive_complements.py)
  - Constructive `Init`-only Lean 4.36.0 proofs (20 theorems): [AlmostAdditiveComplements.lean](./lean/AlmostAdditiveComplements.lean)
