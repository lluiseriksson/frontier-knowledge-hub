# arXiv:2611.35625 — Sharp Two-Branch Threshold for Mixed-Profile Recovery of Hidden Permutation Iterates

- **Paper**: *Mixed-Profile Recovery of Hidden Permutation Iterates* (Mingda Wan, Deyuan Liu, Yihao Hu, Westlake University, 2026).
- **Model ($\mathrm{CompRel}_k(N, m, b)$)**: Given $q$ i.i.d. passive samples $((X_i, \pi(X_i)))_{i=1}^q$ for $\pi \sim \operatorname{Unif}(\mathfrak{S}_N)$ and one nonadaptive batch $U$ of at most $b$ queries (`D` = revealed passive domain), certify $m$ distinct-start pairs $(R_j, \pi^k(R_j))$. Mixed profile: $m = \lfloor N^\gamma \rfloor$, $h = \lfloor N^\delta \rfloor$, $b = m - h$ (`0 < \delta < \gamma < 1`, $k \ge 2$).

## 1. Core Quantitative Results

1. **Sharp Two-Branch 0–1 Threshold (Thm. 1, Cor. 1)**:
   $$Q(N) = \max\left\{(mN^{k-2})^{1/(k-1)},\; (hN^{k-1})^{1/k}\right\}, \qquad \alpha = \frac{\gamma + k - 2}{k - 1}, \quad \beta = \frac{\delta + k - 1}{k}.$$
   - Success probability jumps from $o(1)$ at $q \le (1-\varepsilon)Q(N)$ to $1 - o(1)$ at $q \ge (1+\varepsilon)Q(N)$ at leading constant $1$.
   - Passive-only baseline (`b = 0`): $Q_{\mathrm{pass}}(N) = (mN^{k-1})^{1/k}$.
   - Supply crossover kink: $\alpha = \beta \iff k\gamma = (k-1)\delta + 1$. For $k=3, \delta=1/5$: kink at $\gamma = 7/15$ where $\alpha = \beta = 11/15$, strictly inside the interval where the naive zero-collision union bound fails!

2. **Separation from the Zero-Collision Union Bound (Fig. 2, Lem. 2)**:
   - Zero-collision union bound $b(q+b)/(N-q) = o(1)$ breaks at $3\gamma + \delta = 1$ ($\gamma = 4/15$ when $\delta = 1/5$), whereas collisions stay negligible ($\mathbb{E}[C_{\mathrm{coll}}] = o(h)$) all the way up to $\gamma = 7/15$:
     $$\mathbb{E}[C_{\mathrm{coll}}] \le \frac{b(q+b)}{N - q}.$$
   - Deterministic walk-capacity inequality partitions revealed $k$-walks by first entry $J$ into batch $U$:
     $$W_k(M) \le \min\bigl(H_k(D) + b,\; H_{k-1}(D)\bigr) + (k-1) C_{\mathrm{coll}}.$$

3. **Last-Fresh-Edge Posterior Bound (Lem. 3)**:
   - Unrevealed starts satisfy $\mathbb{P}[\pi^k(r) = c] \le \sum_{j=0}^{k-1} \frac{k-j}{N-d-j} \le \frac{k(k+1)}{2(N-d-k+1)}$.

4. **Independent Budgets & Thin-Boundary $k=2$ Counterexample (Thm. 2, Prop. 1, Lem. 4)**:
   - Outside the thin boundary ($b_N \ge m_N$ or $h_N \ge \eta m_N$), threshold $Q(m_N, b_N) = \max\{(m_N N^{k-2})^{1/(k-1)}, (h_N N^{k-1})^{1/k}\}$ remains sharp at constant $1$.
   - Inside the thin boundary at $k=2$ ($m = \lfloor N^{3/4}\rfloor$, $h = \lfloor 4m^2/N\rfloor \sim 4N^{1/2}$, $b = m - h$): $Q(m, b) \sim 2m$, yet at $q = \lfloor 1.8m \rfloor = 0.9 Q(m, b)$, passive $\lambda_2 \approx 0.81h$ plus hypergeometric nonterminal batch collisions ($\mu_{\mathrm{coll}} \approx 0.45h$) yield `0.81h + b + 0.45h = m + 0.26h > m`, beating $Q(m, b)$ with probability $1 - o(1)$.
