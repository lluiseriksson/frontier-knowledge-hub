# Metric Diophantine Approximation on Power Curves — Sharp Selberg Sieve, Exponent Crossover & Zero-Float Prime Witnesses (`arXiv:2612.00696`)

- **Source paper:** Zirui Jiang (University of Nevada, Reno), *Metric Diophantine Approximation on Power Curves* ([arXiv:2612.00696](https://arxiv.org/abs/2612.00696), `math.NT`).
- **Artifacts:**
  - Zero-float exact verifier: `src/verify_power_curve_prime_approximation.py` (`OVERALL: ALL PASS`, `186 ms`, SHA-256 `b04135b6f175108c50ac96eac11c7df84c26c80897cec3576d823da9b966dd5e`).
  - Zero-dependency Lean 4.36.0 formalization: `lean/PowerCurvePrimeApproximation.lean` (`20/20` theorems, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).

## Key Verified Results & New Sharpenings

1. **Exact Selberg Sieve Diagonalization (`Eq. (3.7)`) & NEW Sharp $|\lambda_d| \le 1$ Tightening (`T9`, `T10`):**
   - Verified in exact $\mathbb{Q}$ across all $Y = 1 \dots 40$: $\lambda_1 = 1$, exact quadratic-form diagonalization $\sum_{d, e \le Y} \frac{\lambda_d \lambda_e}{[d, e]} = L_Y^{-1}$ ($Y \le 25$), $\sum_{j \mid n} \varphi(j) = n$, $\sum_{g \mid d} \mu(g)^2/\varphi(g) = d/\varphi(d)$ (squarefree $d$), and the harmonic lower bound $\sum_{n \le Y} 1/n \le \left(\sum_{a^2 \le Y} 1/a^2\right) L_Y$.
   - **NEW Tightening of Jiang's Sieve Level Window:** Jiang's proof of `Propositions 3.2` and `7.1` uses the crude bound $|\lambda_d| \le d \implies \sum_{d \le Y} |\lambda_d| \le Y^2$ (line 460), yielding $24 \kappa < \min(1-2\theta, 1/2 - 5\theta/8)$ (`2`-prime) and $28\kappa < \min(1-2\theta, 1/2 - 5\theta/8)$ (`3`-prime). Because the optimal Selberg weights actually satisfy $|\lambda_d| \le 1$ for every $d \le Y$ (via the injective squarefree product map $(g, m) \mapsto g m \le Y$, verified across $Y = 1 \dots 40$ in exact $\mathbb{Q}$ and in Lean's kernel for $Y = 1 \dots 8$), $\sum_{d \le Y} |\lambda_d| \le Y$, tightening the admissible sieve exponent from **`24 -> 20`** (`+20%`, 2-prime) and **`28 -> 22`** (`+27.3%`, 3-prime).

2. **Exact Section 2–3 Inequalities & NEW Crossover Theorem $\theta^* = 4/11$ (`T1`–`T8`):**
   - Verified the Vitali packing constant $\frac{1}{2}|\Phi(E)| = \frac{3}{32}|J|$, one-sided window margin $\le \delta/2 < 2^{-\theta}\delta$, exact polynomial proof of `Eq. (2.2)` dyadic Fourier telescoping $(1+u)(1+2u^2) \le 2(1+u^2)^3$ (constant $2$), `Lemma 3.1` dual stationary-phase scaling injection & Huang AM–GM collapse, stationary-phase radius margin, and `Prop. 3.2` dyadic $K$-sum exponent arithmetic ($\nu = 1/8 \implies D^{13/2}, K^{3/2}, K^{5/8}, D^{57/8} < D^8, \delta^{11/8}$).
   - **Exact Error Crossover (`T8`):** The two remainder exponents $1 - 2\theta$ and $1/2 - 5\theta/8$ cross uniquely at $\theta^* = 4/11$ (common gap $3/11$): the stationary-phase term dominates for $0 < \theta < 4/11$, while the zero-mode/box term dominates for $4/11 < \theta < 1/2$.

3. **Density Hypothesis Cubic Mellin Moment, 3-Prime Homogeneity & Weak Duffin–Schaeffer Core (`T11`–`T19`):**
   - Formalized the Lebesgue density bootstrap (`T11`), countable $\theta_\ell, \theta_j$ exhaustion (`T12`), general zero-density $a \ge 2$ window $1 \le b < \min(3/2, 3/a)$ with $\xi = (d-a)/6$ (`T13`), constructive weighted cubic Hölder inequality via exact nonnegative factorization (`T14`), Mellin frequency balance $c_1 + c_2 + c_3 = 0$ + 3-factor telescoping (`T15`), `Prop. 6.2` cutoff constants `1/64, 1/128, 1/1024` & one-sided margin (`T16`, `T17`), and WDS / `Corollary 1.3` exponent consistency (`T18`, `T19`).

4. **Zero-Float Prime-Triple Witnesses Beating Harman–Jones `3/16` (`T20`):**
   - On the $\mathbb{Q}$-linearly independent power-curve point $(x, x^2) = (2^{1/4}, \sqrt{2})$ ($\tau = 2$), pure-integer 4th-power & 2nd-power checks certify:
     - `Theorem 1.1` ($(p, q) \in \mathbb{P}^2, r \in \mathbb{Z}_{>0}$, strictly beating $p^{-1/3}$): `(191, 227, 270)` and `(9133, 10861, 12916)`.
     - `Corollary 1.3` (all three $(p, q, r) \in \mathbb{P}^3$, strictly beating $p^{-1/4}$): `(2791, 3319, 3947)`.
