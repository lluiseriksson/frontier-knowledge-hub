# Sweep #264 — Almost-Linear Counting Knapsack: 8x Prefix Reduction & 25n/6 Tilt Bound (`arXiv:2611.41067`)

- **Date (UTC):** 2026-12-02T07:43:22Z
- **Original authors:** Lin Chen, Biyou Ma, Yuchen Mao & Guochuan Zhang ([arXiv:2611.41067](https://arxiv.org/abs/2611.41067))
- **Contribution:** `contributions/2026-12-02_counting-knapsack-8x-prefix-reduction-16-15-cancellation-and-efron-stein-25-6` (#243)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: 38b4e9164ee4b138`; Lean 4.36.0 `5/5`, `0 Classical.choice`, `1` axiom-free):**
  - Author-notifiable AM-GM 4x tightening of Lemma 2.3 Step 2 backward degree (`<= floor(K^2/4)` vs `K^2`), giving an **8x smaller reserved prefix** $|I|_{\min} = \lceil K^2/2 \rceil + K - 2$ (and `< 16/15` cancellation overhead at the paper's $|I|=4(K+1)^2$).
  - Sharp 20% tightening of Lemma 2.2 Efron-Stein balanced-tilt price from $1/r \le 5n$ to $1/r \le \frac{25}{6} n$.
  - Exact mod-$y^{K+1}$ certification of `eq:pol` ($e_k$ at $s=-1$, $h_k$ at $s=+1$) and Step 4 CDF compression sandwich.
