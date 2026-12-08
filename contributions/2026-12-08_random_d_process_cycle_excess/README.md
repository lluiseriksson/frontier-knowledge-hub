# Excess of Cycles in the Random $d$-Process (`arXiv:2612.10804`)

- **Paper:** *An excess of cycles in the random $d$-process* — Viktor Harangi, Kristóf Márton (`math.CO`, `math.PR`).
- **Core results verified:**
  1. **Refutation of Wormald's mutual contiguity conjecture (`Theorem 1.1`, `Lemma 4.1`, `Appendix C`):** For every integer $d \ge 31$, taking the polynomial observable $h(x) = x^k$ with $k = \lfloor \sqrt{d} \rfloor + 1$ on correlated incident edge times $X = ZU, Y = ZV$ ($Z \sim \operatorname{Gamma}(d+1, 1)$, $U,V \sim U[0,1]$ independent) yields $\sqrt{d-1}\,\operatorname{Corr}(X^k, Y^k) > 1$, so the degree-restricted graph law $\mathsf{P}_{n,d}$ and uniform regular law $\mathsf{U}_{n,d}$ satisfy $d_{\mathrm{TV}}(\mathsf{P}_{n,d}, \mathsf{U}_{n,d}) \to 1$.
  2. **Exact rational moments & integer degree threshold (`Section 4`, `eq. (18)-(22)`):** Verified $\alpha_k = \frac{2k+1}{(k+1)^2}$, $\zeta_{d,k} = \prod_{j=1}^k \frac{d+j}{d+k+j}$, $\operatorname{Corr}(X^k, Y^k) = \frac{\alpha_k(1-\zeta_{d,k})}{1-\alpha_k\zeta_{d,k}}$, the exact $d=31$ witness $(30)\operatorname{Corr}^2 - 1 = 26111476230/2176501238209 > 0$, all $31 \le d \le 528$ via exact integer inequality $(d-1)A^2(Q_0 - P_0)^2 > (B Q_0 - A P_0)^2$, and the rational $e^{12/13} > 5449/2197$ threshold $3434112/3405625 > 1$ for $d \ge 529$.
  3. **Log-convexity & linear obstruction (`eq. (16)`, `Lemma 3.2`):** Verified $\operatorname{Corr}(X, Y) = 3/(d+5) < 1/\sqrt{d-1}$ fails for all $d \ge 2$ (requiring $k \asymp \sqrt{d}$), log-convex correlation propagation $c_j^2 \le c_{j-1} c_{j+1}$, and exact uniform baseline $\lambda_\ell = (d-1)^\ell/(2\ell)$.
- **Artifacts:**
  - Pure-rational / integer degree-threshold verifier: [verify_random_d_process_cycle_excess.py](./verify_random_d_process_cycle_excess.py)
  - Constructive `Init`-only Lean 4.36.0 proofs (20 theorems): [RandomDProcessCycleExcess.lean](./lean/RandomDProcessCycleExcess.lean)
