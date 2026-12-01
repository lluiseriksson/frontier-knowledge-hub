# Radar Report — Fixed-Point-Free Involution Factorizations (`arXiv:2611.41850v1`)

- **Date:** 2026-12-01
- **Source:** Charles Burnette, *Fixed-point-free involution factorizations, discrete limits, medians, and moments*, [`arXiv:2611.41850v1`](https://arxiv.org/abs/2611.41850v1)
- **Domain:** Combinatorial Probability / Analytic Combinatorics / Symmetric Group
- **Contribution Package:** `contributions/2026-12-01_fpfif-spectral-gaps-peeled-density-and-reentrant-quartiles/NOTE.md`

## Key Verified Discoveries

1. **Exact All-$n \ge 9$ Five-Level Low Spectrum & Dual Macroscopic Spectral Gaps:**
   Upgrades Burnette's Proposition `prop:low-factorization-counts` ($X_n \le n$) all the way to $X_n \le 3n - 12$, proving unconditionally that for every $n \ge 9$ only 5 cycle types occur (`n-1`, `n`, `2n-6`, `2n-4`, `3n-12`) with **two linear-width forbidden spectral gaps** $\mathbb{P}(n < X_n < 2n - 6) = 0$ ($n \ge 7$) and $\mathbb{P}(2n - 4 < X_n < 3n - 12) = 0$ ($n \ge 9$).
2. **Peeled-Majorant Global Density Sharpening:**
   Peeling the exact $k=1$ factor $\cosh(\sqrt{z})$ out of $F(z)$ gives $a_n \le [z^n]\cosh(\sqrt{z})\exp(\frac{1}{2}(\operatorname{Li}_2(z)-z))$, sharpening Burnette's Lemma `lem:global-density` ($a_n < \frac{3}{2n^2}$) to **$a_n < \frac{5}{4n^2}$ ($\forall n \ge 1$, global peak $9^2 a_9 \approx 1.234046$)** and **$a_n < \frac{9}{8n^2}$ ($\forall n \ge 64$, sharp at $n=63$)**.
3. **Complete All-$n$ Mode, $Q_1$, $Q_3$, and $\mathrm{IQR}(X_n)$ — Discovering a Re-Entrant 11-Degree $Q_3$ Island:**
   - Unique mode $= n$ iff $n \ne 3$ (mode $= 2$ at $n = 3$).
   - Unique $Q_1(X_n) = n$ for all $n \ge 11$ ($Q_1 = n-1$ for $3 \le n \le 10$, $n$ at $n=1,2$).
   - Unique $Q_3(X_n) = 2n - 4$ and $\mathrm{IQR}(X_n) = n - 4$ for all $n \ge 30$ (and $8 \le n \le 18$), with a **non-monotone 11-degree re-entrant island $19 \le n \le 29$** where $\mathbb{P}(X_n \le 2n-4)$ dips below $3/4$ (minimum $\approx 0.747728$ at $n=21$) and $Q_3(X_n)$ jumps to $3n - 12$ ($\mathrm{IQR} = 2n - 12$).
4. **Verification & Manuscript Audit:**
   - Python zero-float verifier: `AST_AUDIT: 0/0/0 PASS`, `SHA256-16: 1f2d00ea8d86d8bb`, `OVERALL: ALL PASS` (`0.54s`).
   - Lean 4.36.0 kernel: `FPFIFSpectralGapsQuartiles.lean` (4/4 theorems, 1 `[propext]`-only + 3 `[propext, Quot.sound]`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `4.94s`).
   - Confirms all tested exact theorems/certificates of `arXiv:2611.41850v1` and notes 2 minor typos (line 140 `dn-1` for `2d-1`, line 146 *"every $\sigma$ is acme"*).
