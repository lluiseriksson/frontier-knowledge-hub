# Radar Sweep #127 — Hat Guessing Numbers on Bipartite Graphs & Directed Blow-ups (`arXiv:2611.38352`)

- **Date:** 2026-12-01
- **Source:** Žarko Ranđelović, *"Sublinear Bounds for Hat Guessing Numbers on Bipartite Graphs and Directed Blow-ups"* (`arXiv:2611.38352`, `math.CO`)
- **Opportunity ID:** `OPP-2026-12-01-149`
- **Contribution:** [`contributions/2026-12-01_hat_guessing_bipartite_sharp_threshold_and_reduction/NOTE.md`](../contributions/2026-12-01_hat_guessing_bipartite_sharp_threshold_and_reduction/NOTE.md)
- **Status:** **PROVED, VERIFIED & FORMALIZED** (exact zero-float Python `OVERALL: ALL PASS`, SHA-256 `0f58580a89b8e55eeb60c6a118aa212ed469ba215b2048dc3e1b4a8fb874cd18`; Lean 4.36.0 `9/9` theorems, `2/9` 0-axiom, `1/9` `[propext]`-only, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `1.61s` — **318/318 unbroken streak!**)

## Key Unconditional Sharpenings & Exact Finite Resolutions

1. **$9.9 \times 10^6\times$ Threshold Collapse for He–Ido–Przybocki Conjecture (`HG(K_{n,n}) <= n`):** 5-line 2-block construction with difference-of-squares count $C(n) \le (2^n - 1)^2 < 2^{2n}$, exact density $\rho > 1/4$, and miracle cancellation $M = 8(n+1)\ln 2 \implies e^{-M/q} = 1/256$ proves $\HG(K_{m,n}) \le m$ whenever $2n \le e^{(m+1)/256}$, in particular **$\HG(K_{n,n}) \le n$ for ALL $n \ge 2{,}140$** (0-axiom Lean 4 Taylor-24 kernel cert + elementary induction; refined to $n \ge 1{,}938$ vs `Proposition 6`'s $n \ge 19{,}240{,}980{,}774$).
2. **Extreme-Point / Injective-Multiset / Jensen Sharpening of `Lemma 3`, `Lemma 4`, & `Theorem 1`:** Cuts `Lemma 3`'s $e^2$ density loss to $e^{1/2+O(1/t)}$ (`extreme_point_swap_strict`), saves $\approx 3^d$ on cube-restriction count via $\sum_{h=1}^{b_j}\binom{q}{h} \le \binom{q+b_j-1}{b_j}$, sharpens `Lemma 4` to $(1 - e^{-M/q})^q$, and sharpens `eq:fine`'s second-order constant from `-3` to `-1`.
3. **$2\times$ Sharp Integer Blocking-Set Recursion $B_q(d)$ (`Lemma 12`) & Explicit `Lemma 13`:** Exact recursion $B_q(d+1) = \lfloor \frac{q B_q(d) - 1}{q - 1} \rfloor + 1$ gives exact $B_2(d) = 2^d$, strictly beats `Lemma 12` at every $d \ge q$, and proves $|S|/q > e^{d/q}/e$ (literal $2\times$ sharpening of $e^{d/q}/(2e)$); parametric Poissonisation $\lambda = \alpha k$ removes "sufficiently large" from `Lemma 13` and nearly doubles its exponent.
4. **Exact Non-Asymptotic Feedback-Interface Reduction (`Corollary 11`):** Proves $\HG(G) \le \max_{j} \HG(K_{|A_j|, |B_j|})$ with zero asymptotic loss, upgrading `Corollary 11` to $\HG(H(n_v)) \le \max_{a \in I} \HG(K_{n_a, \sum_{w \in B_a} n_w})$ so it automatically inherits any future $O(n^{1-\varepsilon})$ progress on `Problem 16`.
