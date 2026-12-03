# Frontier Radar — Sweep #1100: Metric Diophantine Approximation on Power Curves — Sharp Selberg Sieve, Crossover $\theta^* = 4/11$ & Prime Witnesses (`arXiv:2612.00696`)

- **Date:** 2026-12-03
- **Paper:** Zirui Jiang (UNR), *Metric Diophantine Approximation on Power Curves* ([arXiv:2612.00696](https://arxiv.org/abs/2612.00696), `math.NT`)
- **Contribution:** `#1065` — [`contributions/2026-12-03_power_curve_prime_approximation/NOTE.md`](../contributions/2026-12-03_power_curve_prime_approximation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-03-1123` | **Ledger ID:** `LEM-2026-12-03-14806`
- **Running Total:** **3,360 / 3,360** verified Lean 4.36.0 theorems (`0 sorry`, `0 Classical.choice`).

## Key Verified Deliverables

1. **Exact Selberg Sieve Diagonalization & NEW Sharp $|\lambda_d| \le 1$ Tightening (`T9`, `T10`):** Verified `Eq. (3.7)` in exact $\mathbb{Q}$ across $Y = 1\dots 40$ (diagonalization exact up to $Y=25$, $\sum_{j\mid n}\varphi(j)=n$, $\sum_{g\mid d}\mu(g)^2/\varphi(g)=d/\varphi(d)$, and kernel audit $Y=1\dots 8$). Tightened Jiang's crude $|\lambda_d| \le d$ (`sum <= Y^2`) to the sharp bound $|\lambda_d| \le 1$ (`sum <= Y`), expanding the admissible Selberg $\kappa$-window from **`24 -> 20`** (`+20%`, 2-prime `Prop. 3.2`) and **`28 -> 22`** (`+27.3%`, 3-prime `Prop. 7.1`).
2. **Exact Section 2–3 Inequalities & NEW Error Crossover $\theta^* = 4/11$ (`T1`–`T8`):** Proved exact polynomial dyadic Fourier telescoping $(1+u)(1+2u^2)\le 2(1+u^2)^3$, Vitali packing constant `3/32`, window margin $\le \delta/2$, `Lemma 3.1` dual stationary-phase scaling & AM–GM collapse, dyadic $K$-sum exponents ($\nu=1/8 \implies D^8, \delta^{11/8}$), and exact crossover $\theta^* = 4/11$ (common gap `3/11`).
3. **DH Cubic Mellin Moment, 3-Prime Homogeneity & WDS Core (`T11`–`T19`):** Formalized Lebesgue density bootstrap, countable exhaustion, general zero-density $a\ge 2$ window $1\le b < \min(3/2, 3/a)$, constructive weighted cubic Hölder via exact polynomial factorization, Mellin balance + 3-factor telescoping, cutoff constants `1/64, 1/128, 1/1024`, and WDS / `Corollary 1.3` exponent consistency.
4. **Zero-Float Prime-Triple Witnesses Beating Harman–Jones `3/16` (`T20`):** Certified on $(2^{1/4}, \sqrt{2})$ (`tau=2`): `(191, 227, 270)` & `(9133, 10861, 12916)` strictly beating $p^{-1/3}$ (`Thm. 1.1`), and all-3-prime `(2791, 3319, 3947)` strictly beating $p^{-1/4}$ (`Cor. 1.3`).
5. **Verification:** Python `ALL PASS` (`186 ms`, SHA-256 `b04135b6f175108c50ac96eac11c7df84c26c80897cec3576d823da9b966dd5e`) + Lean 4.36.0 `20/20` (`0 sorry`, `0 warnings`, **`0 Classical.choice`**).
