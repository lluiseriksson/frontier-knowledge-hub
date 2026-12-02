# Knowledge Radar — Sweep #317 (`2026-12-02`)

- **Paper:** Guantao Chen, Qiong Fan & Chunxiang Wang, *"Set-coloring Erdős–Gyárfás functions"* (`arXiv:2612.01688`)
- **Contribution:** `#298` (`contributions/2026-12-02_set_coloring_erdos_gyarfas_sharp_fractional_and_exact_families/`)
- **Opportunity ID:** `OPP-2026-12-02-344`
- **Status:** Verified (Zero-float Python `OVERALL: ALL PASS`, SHA-256 `c3533bf3424b2e4285ac632db95b15fd7e0bedca132607af3ccc93e3afac77d9`; Lean 4.36.0 `20/20` theorems, `6.70s`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `4` `[propext]`-only).

## Key Findings & Upgrades
1. **$S_n$-Symmetrization & Exact Turán Plateau for $\Phi(n, p, \lambda)$:** Collapses the $2^{\binom{n}{2}}$-variable LP of Theorem 1.6 to a 2-constraint Legendre–Fenchel dual of $k_p(\overline{F})$, proving $\Phi(n, p, \lambda) = \lambda$ for all $1 \le \lambda \le \lambda_{\mathrm{Tur}}(n, p) = \frac{\binom{n}{2}}{\binom{n}{2} - t_{p-1}(n)}$ and $\lambda_{\mathrm{Tur}}(n, p) > p - 1$ for all $n \ge p \ge 3$ (hence $\Phi(n, p, q) = q$ for every $1 \le q \le p - 1$).
2. **Exact Finite-$n$ Moon–Moser Closed Form for $\Phi(n, 3, \lambda)$:** Proves $3 n h_3(F) + 4 e^2 \le e(3n^2 - 4n)$ and $\Phi(n, 3, \lambda) \ge \frac{2(n-1)}{3n - 4 - (n-2)\lambda}$ for all $n \ge 3, \lambda \in [1, 3]$, with **exact equality** at every divisor $r \mid n$ ($2 \le r \le n/2$) via $\overline{T(n, r)}$ ($\lim_{n\to\infty} \Phi(n, 3, 3 - 2/r) = r$).
3. **Explicit Linear-Period Attainment of Theorem 1.6(ii):** For every prime power $q_0 = p - 1$ and $n \le q_0^k$, linear functionals on $\mathbb{F}_{q_0}^k$ explicitly attain $f_{q_0^{k-1}}(n, p, (p-1)q_0^{k-1}) = (p-1)q_0^{k-1}$ with linear period $d = q_0^{k-1} < n$; plus exact integrality gap witness $f_2(6, 3, 4) = 4 < 2 f_1(6, 3, 2) = 6$.
4. **Three New Zero-Error Infinite Families Extending Theorem 1.4(i):** Exact $f_s(n, p, sQ - d)$ with zero error for $p = 4d+3$ ($s\binom{n}{2} - \lfloor n/4 \rfloor$), $p = 10, d = 2$ ($s\binom{n}{2} - (2\lfloor n/7 \rfloor + \mathbf{1}_{n\bmod 7 \ge 4})$), and $p = 4d+2, d \ge 3$ ($s\binom{n}{2} - \lfloor (n+1)/4 \rfloor$).
