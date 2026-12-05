# arXiv:2611.35200 — Explicit $O(1)$ Tree Code (Dittmer–Ostrovsky)

- **Paper**: *Explicit $O(1)$ Tree Code* (Samuel Dittmer & Rafail Ostrovsky, 2026).
- **Main Result (`Theorem 1`)**: First explicit deterministic online binary tree code achieving simultaneously **$O(1)$ output alphabet size**, **constant relative Hamming distance**, and **$O(t)$ total / $O(\log^2(t+2))$ worst-case word operations per incoming bit** (and $O(t^2)$ bit operations at depth $t$), resolving the 30-year explicitness problem of Schulman (1992/1996) unconditionally.

## 1. Proof & Algorithmic Architecture

1. **Two-Pass Local Convolutional Encoder (`Lemma 2`, `Lemma 3`)**:
   - Length-$r$ brute-force vector tuple $A_0 = (0,0,0,0,0,0,1), A_1, \dots, A_{r-1} \in \mathbb{F}_2^7$ found in $O(2^{7r} r^2)$ ops; first-moment union bound forces failure probability $\le \sum_{h=2}^{\infty} 2^{-h-1} = \tfrac{1}{4} < 1$, giving $> \ell/2$ differing outputs for every prefix $\ell \le r$.
   - Interleaving 7 second-stage encoders across residue classes mod $r$ extends distance to $\ell \le r^2$ with output in $\mathbb{F}_2^{49}$ and at least $\ell/4$ differing local symbols (`Lemma 3`).

2. **Reciprocal-Sum Zero Bound over $\mathbb{F}_p$ (`Lemma 4`)**:
   - For nonempty $A \subseteq \mathbb{F}_p$ and nonzero weights $w_j \in \mathbb{F}_p^\times$, clearing denominators gives numerator $F(z) = \sum_{j \in A} w_j \prod_{k \in A \setminus \{j\}} (z - k)$. Evaluating at any $a \in A$ gives $F(a) = w_a \prod_{k \ne a}(a-k) \ne 0$, proving $\deg F \le |A|-1$ and hence $R(t) = \sum_{j \in A} w_j / (t - j)$ has at most $|A|-1$ roots in $\mathbb{F}_p \setminus A$.

3. **$\operatorname{lcp}$-Shifted Check Vectors & Phase Analysis (`Lemma 5`–`Lemma 9`)**:
   - Pack $b \le d^2 < 2b$ bits into $v_i \in \mathbb{F}_p^d$ ($p > n = 2^{7d}$), shift by $s = \operatorname{lcp}_{7d}(j, i) < 7d$ into $\mathbb{F}_p^{8d}$, and form
     $$q_i = \sum_{j=0}^{i-1} \frac{\operatorname{shift}_{\operatorname{lcp}(j,i)}(v_j)}{i - j} \in \mathbb{F}_p^{8d}.$$
   - Let $e_j(t) = r_j + \operatorname{lcp}(j,t)$, $k_t = \min_{j \in S, j < t} e_j(t)$, and $M_t = \{j \in S : j < t,\, e_j(t) = k_t\}$.
   - **No Return (`Lemma 6`)** & **Two Phases (`Lemma 7`)**: Since $\operatorname{lcp}(j,t) - \operatorname{lcp}(i,t)$ is non-increasing in $t$ (`Lemma 5(2)`), once $j$ leaves $M_t$ it never returns; hence $j \in M_t$ hits at most 2 consecutive phases.
   - **Left Half (`Lemma 8`)** & **Packet Distance (`Lemma 9`)**: Choosing $2h \le |F| < 4h$ and taking the aligned left half $J = [c, c+h/2)$ keeps $|J| > |F|/8$ while fixing $M_t = M_c$ on all of $J$ (`Lemma 5(3),(4)`). Summing selected intervals gives $N \ge (T-a)/8$ and $N \le g + 2|S| \le 3g$, forcing packet relative distance $\alpha \ge 1/24$.

4. **Bitwise Smearing & Pipelined Infinite Horizon (`Lemma 10`–`Theorem 12`)**:
   - Spielman linear ECC turns $Z_i = (B_i, q_i) \in \mathbb{F}_2^{256b}$ into $(\mathbb{F}_2^K)^b$ with distance $\epsilon$, achieving finite horizon distance $\delta = \min\{\tfrac{1}{16}, \tfrac{\alpha\epsilon}{2}\}$. Overlapping geometric horizons $(D, \rho D)$ with $\rho \ge 2/\delta$ guarantee infinite-stream distance $\delta - 1/\rho \ge \delta/2$.
