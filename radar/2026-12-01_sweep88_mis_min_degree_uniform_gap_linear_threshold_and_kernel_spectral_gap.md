# Frontier Radar — Maximal Independent Sets With Bounded Minimum Degree (`arXiv:2611.41396v1`)

- **Paper:** Guorong Gao, Ziyan Zhang, & Hongbin Zhao, *Maximal independent sets in graphs with bounded minimum degree*, [`arXiv:2611.41396v1`](https://arxiv.org/abs/2611.41396v1) (2026).
- **Contribution Package:** `contributions/2026-12-01_mis-min-degree-uniform-gap-linear-threshold-and-kernel-spectral-gap/`

## Key Discoveries & Machine-Verified Artifacts

1. **Uniform $s$-Independent Structural Gap ($2^{s-1}\times$ Sharper):** Replaces `Lemma 4.2`'s exponentially decaying $c_s = 2^{-(s+4)} \to 0$ with the uniform constant gap $c_s^{\mathrm{unif}}(q) > \frac{1}{32}$ via the single linear degree rule $D_j = 3j + 17$ ($9^{j+5} > 8^{j+5}$, telescoping cumulative loss $< 1/32$).
2. **Explicit Linear Effective Threshold $n_0(k) = 76k + 3800$:** Makes `Theorem 1.2` and `Theorem 1.3`'s non-effective *"sufficiently large $n$"* completely explicit and **linear in $k$** using zero-float bounds $\log(9/8) > 2/17$, $\log 3 < 11/10$, and the convex endpoint inequality $4j + 53 + 153/j \le 4s + 206$.
3. **Exact $q = 2$ Kernel Spectral Gap ($16 \to 13$) & Universal $B^{q-1} - 1$ Gap:** Proves universally in Lean 4 that no $q=2$ kernel achieves extension sum $14$ or $15$ (gap $3$), generalizing to $B^{q-1} - 1$ for $q$ blocks of size $B$.
4. **Exhaustive $s = 1\dots 4$ Audit & $s = 4$ Moon–Moser Split:** Certifies the $s = 4$ ($k = 6$) split ($K_4$ & $2K_2$ for $q = 0$, only $2K_2$ for $q = 1, 2$) and exact $\mis = 17$ on explicit 9-vertex $\B_{2,1,1}$ graphs (`AST 0/0/0`, `SHA256-16: 6ad77791087a573f`, Lean 4.36.0 5/5 `0 Classical.choice`).
