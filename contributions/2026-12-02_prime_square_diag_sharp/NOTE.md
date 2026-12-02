# Diagonal Approximation in Prime-Square Chains (`arXiv:2612.00975`): 4×+ Sharper Exponent Bound, Exact Single-Prime Witness, Independent Zero-Float Reproduction of $k_*, h$ & All 38 Close Triples, and +20% Transference Reach

- **Target paper:** Irina Yaroshevskaya, *"Diagonal Approximation in Prime-Square Chains: A Joint Summary of Results and Computations"*, [`arXiv:2612.00975`](https://arxiv.org/abs/2612.00975) (`math.NT`).
- **Artifacts:**
  - Exact zero-float verifier: [`src/verify_prime_square_diag_sharp.py`](src/verify_prime_square_diag_sharp.py) (`python -W error`, `OVERALL: ALL PASS`, SHA-256 `9cfa3688b935f78c305c5179435f3f8ce1837f424fd8c480a592a288d9d54c04`)
  - Certificate JSON: [`certificates/prime_square_diag_sharp_cert.json`](certificates/prime_square_diag_sharp_cert.json)
  - Zero-dependency, zero-`Classical.choice` Lean 4.36.0 proof: [`lean/PrimeSquareDiagSharp.lean`](lean/PrimeSquareDiagSharp.lean) (**20/20** theorems, `0 sorry`, `0 warnings`, **`0 Classical.choice`** — upgrading Section 6's `Classical.choice`-dependent modules!)

---

## 1. Executive Summary of New Results & Independent Certifications

Yaroshevskaya notes in Sections 1 and 7 of `arXiv:2612.00975` that her computer-assisted exact certificates have *"not [been] independently reproduced by another author"* and that her Section 6 Lean 4 declarations depend on `Classical.choice`. We provide an independent zero-float exact reproduction **and** four rigorous sharpenings:

### Theorem 1 — 4×+ Sharper Unconditional Exponent in Theorem 2.2 & Exact Single-Prime Identity
1. **4×+ Smaller Exponent (Taking Better Than the 4th Root of Theorem 2.2):**
   For every finite set of primes $S$ with $|S| = s \ge 1$ and every $0 < \delta \le 1/2$, set $m_1 = \lceil 1/\delta \rceil$ and $h_1 = \lceil \log_2 m_1 \rceil = h - 1$ (where $h = \lceil \log_2 \lceil 2/\delta \rceil \rceil$). Taking $r = s h_1$, $d = s r = s^2 h_1$, and $N = m_1^d \le 2^{s^2 h_1^2}$:
   - Two integers $0 \le x < y \le N$ in the same half-open $1/m_1$-cube satisfy $\|k / p^{n^2}\| < 1/m_1 \le \delta$ for $k = y - x \in [1, N]$ and all $1 \le n \le r$.
   - For every omitted coordinate $n \ge r + 1 = s h_1 + 1$, since $(s h_1 + 1)^2 = s^2 h_1^2 + 2 s h_1 + 1 > s^2 h_1^2 + h_1$, we have $p^{n^2} \ge 2^{(sh_1+1)^2} > 2^{h_1} N \ge m_1 N \ge N/\delta$, hence $\|k / p^{n^2}\| \le N / p^{n^2} < \delta$.
   - Therefore:
     $$u_S(\delta) \;\le\; \lceil 1/\delta \rceil^{s^2 h_1} \;\le\; 2^{s^2 (h - 1)^2} \qquad\text{(vs. Yaroshevskaya's } 2^{4 s^2 h^2}\text{)}.$$
   At $s = 3, \delta = 1/57$ ($h = 7, h_1 = 6$), this tightens the upper bound from $2^{1764}$ to $57^{54} < 2^{324}$ — a **`5.44×` smaller exponent (`2^{1440}` times smaller)**!
2. **Exact Single-Prime Identity (Zero Error Term):**
   For every single prime $p$ and every $0 < \delta \le 1/2$, $k = p^{a_p(\delta)^2}$ obeys $\|k/p^{n^2}\| = 0$ ($n \le a$) and $k/p^{n^2} \le p^{-(2a+1)} < \delta$ ($n \ge a + 1$), while $p^{a^2} \mid k$ for every witness by Theorem 2.1, yielding the exact identity:
   $$u_{\{p\}}(\delta) \;=\; D_{\{p\}}(\delta) \;=\; p^{a_p(\delta)^2}.$$

---

### Theorem 2 — Independent Zero-Float Reproduction of Theorem 3.1 & Proposition 3.2
1. **Exact Rational Maximum for $k_* = -14057403874393228150222683135$ (Upgrading Decimal `0.01743851492`):**
   Independently certified across all levels $n \ge 1$ (up to $2^{100}, 3^{81}, 5^{49} > 2|k_*|$) in both pure-integer Python and the Lean 4.36.0 kernel:
   $$D(k_*) \;=\; P_5(k_*) \;=\; \frac{50752758169861001567877}{2910383045673370361328125} \;=\; \frac{50752758169861001567877}{5^{35}} \;<\; \frac{1}{57}$$
   (attained at $p = 5, n = 6$, since $5 \parallel k_*$).
2. **Independent Exact Certification of $h = 3914458306129929505181663745$:**
   Certified in both Python and Lean 4.36.0 that $2^9 \parallel (h - 1)$ and
   $$D(h) \;=\; P_2(h - 1) \;=\; \frac{21611019521}{1099511627776} \;=\; \frac{21611019521}{2^{40}} \;<\; \frac{1}{50}$$
   (attained at $p = 2, n = 7$).
3. **Exact Collision Arithmetic (Proposition 3.2):**
   Independently kernel-verified both benchmarks: $X = 10^{12} \implies L = 1418493632083, |t| \le 836987264164$; and $X = 10^{15} \implies L = 1046664901372974, |t| \le 93329802745946$.

---

### Theorem 3 — 2×-Sharper First-Gap Lemma & Independent Zero-Float Certification of All 38 Close Triples + `(-66, 650, 553)`
1. **Sharper First-Gap Lemma:** Whenever $a \in \mathbb{Z} \setminus \{0\}$, $0 < x \le y$, and $|a + b e^{-x} + c e^{-y}| \le 1/2$, we prove constructively:
   $$|b| + |c| \;\ge\; \frac{e^x}{2} \qquad\text{and}\qquad \max(|b|, |c|) \;\ge\; \frac{e^x}{2\big(1 + e^{-(y - x)}\big)} \;>\; \frac{e^x}{4} \quad (y > x),$$
   approaching **$e^x / 2$** (a **2× tightening** over $e^x / 4$) as $y - x \to \infty$.
2. **Zero-Float Rational-Interval Certification of All 38 Close Triples in Table 1:** Using exact rational series bounds for $\log 2, \log 3, \log 5$ via $2\operatorname{artanh}(1/m)$ (zero floating-point operations!), we verify all 38 triples $(n, m, \ell)$ from $(32, 25, 21)$ to $(39268, 31191, 25770)$ satisfy $\operatorname{diam} < W(n) = (1 + \lfloor\log_2 n\rfloor)^2 \log 2$ with zero intervening periods.
3. **Exact Big-Integer Kernel Proof of `(-66, 650, 553)` at $n = 35$:** Certifies $Q_1 = 2^{1225} < Q_2 = 5^{529} < Q_3 = 3^{784}$ and
   $$0 \;<\; \left|-66 + 650\frac{Q_1}{Q_2} + 553\frac{Q_1}{Q_3}\right| \;<\; \frac{1}{3887638} \;<\; e^{-\sqrt{\log Q_1}/2}.$$

---

### Theorem 4 — Tighter Pigeonhole Transference (+20% Reach Boost for Free) & Zero-`Classical.choice` Quartic Norm Symmetry
1. **Pure Integer-Power Bounds on $\alpha, \beta$ & +20% Transference Reach:**
   Since $2^{25} = 33554432 < 43046721 = 3^{16}$ and $2^9 = 512 < 625 = 5^4$, we have $\alpha = \sqrt{\log 2/\log 3} < 4/5$ and $\beta_0 = \sqrt{\log 2/\log 5} < 2/3$ purely from integer powers, hence $1 + \alpha + \beta_0 < 37/15 < 5/2$ for all $n \ge 60$. Since $(M + 1)^3 > M S + 1$ holds whenever $M^2 \ge S$, setting $S = \lfloor 5n/2 \rfloor$ tightens Lemma 5.2's $M = \lceil\sqrt{3n}\rceil$ to $M = \lceil\sqrt{5n/2}\rceil$, immediately boosting Theorem 5.5's exclusion reach from $N_K = 2^{2K}/3$ to **$\frac{2}{5} \cdot 2^{2K}$ (an exact `6/5 = +20%` gain, from $5.0 \times 10^{1805}$ to $6.0 \times 10^{1805}$, using the exact same $K = 3000$ enumeration!)**.
2. **Constructive Quartic Norm Symmetry:** Proves unconditionally over $\mathbb{Z}$ (`0 Classical.choice`) that $Q_h(x, y, z) = (h_0^2 y z - h_1^2 x z - h_2^2 x y)^2 - 4 h_1^2 h_2^2 x^2 y z$ is fully symmetric in $(h_0^2 y z, h_1^2 x z, h_2^2 x y)$.

---

## 2. Verification Summary

- **Python Verifier (`python -W error`):** `OVERALL: ALL PASS`, zero floats, SHA-256 `9cfa3688b935f78c305c5179435f3f8ce1837f424fd8c480a592a288d9d54c04`.
- **Lean 4.36.0 (`-DwarningAsError=true`):** `20/20` theorems in [`PrimeSquareDiagSharp.lean`](lean/PrimeSquareDiagSharp.lean), `0 sorry`, `0 warnings`, **`0 Classical.choice`** verified via `#print axioms`.
