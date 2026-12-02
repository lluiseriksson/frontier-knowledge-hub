# Sweep #183 — Exact Global Prefix Duality, Small-$m$ Breakthrough & $250\times$/$274{,}725\times$ Threshold Collapses (`arXiv:2611.38209`)

- **Source:** Jianan Lin, *An Improved Lower Bound for Randomized Online Scheduling* (`arXiv:2611.38209`).
- **Contribution:** [`contributions/2026-12-01_online-scheduling-prefix-duality-small-m-and-threshold-collapse/NOTE.md`](../contributions/2026-12-01_online-scheduling-prefix-duality-small-m-and-threshold-collapse/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-01-207`
- **Headline results:**
  1. **Exact Global Prefix Duality:** For ANY prefix profile (even non-monotone or multi-block), $Q[p] \ge 1 - e^{-(1 - x - y^*(x))}$ with $y^*(x) = x e^{1/2 - x}$, uniquely attained by Lin's single flat block; exact 1D collapse certifies $\sup_{p,x} \Phi_\infty[p,x] \in (1.583376664, 1.583376665) < \frac{e}{e-1} + \frac{1}{714}$ (proving $1/715$ is the sharpest possible unit fraction).
  2. **Small-$m$ breakthrough vs. $\sigma_m$ (Lin Section 5):** $(K, D) = (1, 2)$ beats the 1994 Chen–van Vliet–Woeginger / Sgall bound $\sigma_m$ for ALL even $m \ge 4$ ($R_4^* \ge 40/27 > 256/175$) and ALL odd $m \ge 31$.
  3. **$274{,}725\times$ & $250\times$ threshold collapses:** $R_m^* > \frac{e}{e-1}$ for ALL even $m \ge 294$ and ALL $m \ge 364$; and $R_m^* \ge \frac{e}{e-1} + \frac{1}{715}$ for ALL $m \ge 400{,}000$ (vs. Lin's $m \ge 10^8$, via stationary-point cancellation of $O(1/m)$ rounding error).
  4. **Exact $\alpha \ge 3$ & 3-batch $(u, 2u, 4u)$ $4/3$ barriers.**
- **Verification:** Zero-float Python verifier (`AST 0/0/0`, `SHA256-16: cb91e061e65246b2`, `OVERALL: ALL PASS`); Lean 4.36.0 `OnlineSchedulingSharp.lean` (`7/7` theorems, `0 warnings`, `0 sorry`, `0 Classical.choice`, `2` axiom-free).
