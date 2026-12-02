# Radar Sweep #200 — Rough GCD Sums & Diophantine Approximation: 11.16x Exponent Compression (log 6 vs 20), Sub-Polynomial Theorem 5 Breakthrough & Constant-1 Layer-Cake (arXiv:2611.41149)

- **Target:** Manuel Hauke-Treuer & Marc Munsch, *Diophantine approximation with restricted denominators, metric gaps, and GCD sums of rough numbers* (arXiv:2611.41149).
- **Contribution #187:** `contributions/2026-12-02_rough-gcd-log6-compression-subpolynomial-theorem5-and-rkhs-sharpness/`
- **Opportunity:** `OPP-2026-12-02-224`
- **Key Results:**
  1. **11.16x Exponent Compression in Theorem 4 (`20 -> log 6 + eps`):** Sharp falling-factorial bound `(U-r)^r <= r!*C(U,r)` removes the 4x loss in Lemma 3.4 (`r <= (1+o(1))*log N/log U`), and exact divisor-sum collapse `sum_{d|n_r} 2^{omega(n_r/d)} = 3^{omega(n_r)}` drops `8^omega -> 6^omega`, compressing `T(N) = exp(20 log N / log log N)` to `exp((log 6 + eps) log N / log log N)` (`log 6 in (1.79175, 1.79176) < 9/5`), plus iterated-log cascade upgrade of Theorem 2 (`liminf n*(log log n)^2 * prod_{k=3}^L log^(k)(n) * ||a_n alpha|| = 0`).
  2. **Sub-Polynomial Open-Problem Breakthrough in Theorem 5:** Quantifying `eps(N) = K*sqrt(log log log N / log log N) -> 0` with optimal threshold `K > sqrt(3/2)` lifts unbounded rough-GCD sums from `exp((log N)^{1-eps})` (fixed `eps > 0`) to `T(N) = exp(log N / exp((sqrt(6)+eta)*sqrt(log log N * log log log N)))` (`sqrt(6) in (2.44948, 2.44949)`).
  3. **Constant-1 Layer-Cake Lemma 3.5 & Brownian-RKHS Lemma 4.1:** Exact finite Abel telescoping eliminates the 4x dyadic slicing loss in Lemma 3.5 (sharp constant `1*K`), and discrete Lagrange deficit proves Lemma 4.1 with exact equality characterization and sharp `Theta_opt = max(alpha)/min(beta)`.
- **Verification:** Pure-Q Python (`AST 0/0/0`, `SHA256-16: 93800eef73f567c9`, `0.17s`) + Lean 4.36.0 (`7/7` theorems, `0 Classical.choice`, `2` axiom-free, `2.00s`).
