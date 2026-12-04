# arXiv:2612.05526 — Tight Bounds for Online TSP on the Half-Line

- **Paper:** *Tight Bounds for Online TSP on the Half-Line* (`arXiv:2612.05526`, `cs.DS`, Tianhang Lu, Runtian Ren, Shengcai Liu)
- **Sweep / Cycle:** MSI Autonomous Knowledge-Scout Cycle #347 (**5,900 Theorems Milestone**)
- **Verification Status:** **CLEAN PASS** (Pure-stdlib zero-float $\mathbb{Q}(c)$ exact number-field + Farkas certificate + adversary + simulator verifier `OVERALL: ALL PASS` + 20-theorem zero-dependency constructive Lean 4.36.0 proof with `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Summary of Results Audited & Verified

1. **Exact Number-Field Arithmetic in $\mathbb{Q}(c) = \mathbb{Q}[c]/(4c^4 + 3c^2 - 16c - 12)$ & Root Isolation (`Theorem thm:main`, `Appendix app:lower`):**
   - Verified Descartes' rule of signs (`1` sign change) for $\mathcal{P}(c) = 4c^4 + 3c^2 - 16c - 12$, proved rational bounds $81/49 < c < 7/4$, and computed an exact rational isolating interval $[l, h]$ of width $10^{-25}$ (together with the paper's $10^{-20}$ grid check) with $\mathcal{P}(l) < 0 < \mathcal{P}(h)$ and exact positive lower bounds on every numerator/denominator polynomial via shifted Taylor bounds $q_0 - \sum_{i \ge 1} |q_i|(h-l)^i > 0$.
   - Independently verified all exact field identities in $\mathbb{Q}(c)$:
     - `eq:gap`: $u\frac{3(u-1)+(3-u)\lambda(u)}{2} + (2-u)\lambda(u) + u - 2 - \frac{1-(3-u)\lambda(u)}{2u-3} = \frac{\mathcal{P}(u)}{4u(2u-3)} = 0$,
     - $\gamma b = 3/2$, $b + 1/2 = cw = c(1+k)$, $\alpha f + \kappa \lambda = 1$, $f = \frac{c(3\gamma + \kappa \lambda)}{2} + \beta\lambda + c - 2$,
     - $\eta = \frac{(5-c)w - 4 - d}{2}$, and `eq:lateright` extremal boundary $R_0 - 1 = -\frac{\mathcal{P}(c)}{4c(c-1)(2c-3)} = 0$.

2. **Four-Request Adversary & Extremal Branch Margins (`Section sec:adversary`, `Lemmas lem:mid, lem:order`):**
   - Verified $0 < Y < q < \theta < 1/2$ and $1 < w < a < c < f < b < 2$, plus $L_*(y) \le U_*(y)$ across a dense rational grid on $[0, Y]$ with exact equality at $y = Y = \frac{3/2 - 2\gamma}{3/2 - \gamma}$.
   - Checked the early-visit margins `eq:early` at $h = h_-$, $B = 2h_- + 1 - M_0$ (confirming slopes $2k-1, 2, 3-3\gamma > 0$ and endpoint margins exceeding $0.1819, 0.1267, 0.1635$) and late-visit extremal margins (`O - t > 0.0089`, `2t - 2h + R - 2X + q > 0.7597`, `eq:lastmid` slack `> 0.0119`) inside $\mathbb{Q}(c)$ with exact Taylor interval certification.

3. **Dual Farkas Certificates for Case Tables (`Tables tab:fresh, tab:left, tab:age`):**
   - Verified the exact Farkas linear combination for the direct row of `Table tab:fresh`:
     $O - wR = a_1 + \frac{c(a_2 + a_3 + a_5) + a_4}{c+1} + \frac{c-1}{c+1}\ell + \frac{cg}{c+1}\Delta + \left(1 + \frac{cd}{c+1} - w\right)R$
     with all weights strictly nonnegative in $\mathbb{Q}(c)$ (`1 + cd/(c+1) - w > 0`).
   - Verified all 4 cells of `Table tab:left` via explicit nonnegative Farkas dual weights $(\mu_i \ge 0)$ eliminating $(t, p, \ell, D)$ to prove $O \ge wR$ and $O \ge ((4 + 2\eta + d)/(5-c))R = wR$.
   - Verified the free-cost $81/49$ credit elimination $49T \le 81O$ (`j' + i/16 >= 17(i+j')/32`), age-credit implication (`Direct`), and ran an exact rational $1$-Lipschitz online/offline adversarial trajectory check (`OPT <= c_hi * OPT`) across worst-case inputs.

## Artifacts
- Zero-float Python verifier: [`verify_online_tsp_halfline.py`](verify_online_tsp_halfline.py)
- Deterministic JSON certificate: [`cert_online_tsp_halfline.json`](cert_online_tsp_halfline.json)
- Zero-dependency constructive Lean 4.36.0 proof (20 theorems, `0 Classical.choice`, `0 sorry`, `-DwarningAsError=true`): [`OnlineTspHalfline.lean`](OnlineTspHalfline.lean)
