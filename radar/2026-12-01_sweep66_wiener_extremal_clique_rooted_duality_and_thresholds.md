# Radar Sweep #66 (2026-12-01) — Clique-Rooted Tree Wiener Asymptotics, Level-Wise $\mu_r$ Bounds, $n=2d$ Duality Classification, & $d=5$ Threshold Proof (`arXiv:2611.41641v1`)

- **Date:** 2026-12-01
- **Sweep / Contribution / Opportunity:** Sweep #66 / Contribution #76 / `OPP-2026-12-01-84`
- **Target paper:** Stijn Cambie, *"Maximum total distance under radius and diameter constraints: algorithms, asymptotics, and structure"* ([`arXiv:2611.41641v1`](https://arxiv.org/abs/2611.41641), `math.CO`, Nov 2026).
- **Relevant `lluiseriksson` repositories:** `graph-theory-spectral-ramsey`, `combinatorics-extremal-graphs`.
- **Anti-overlap check:** 100% disjoint from Erdős #86 (`HypercubeC4`, `pc-main`), Yang–Mills (`lenovo-ym`), and all 75 prior hub contributions.

## Four Complete Unconditional Theorems Delivered

1. **Exact Clique-Rooted Tree Asymptotics for All Odd Diameters $d = 2r+1$:** Proved exact all-$n$, all-$k$ Wiener identity $W(G) = \frac{1}{2}n^2 + n\sum D_i - \sum(\frac{1}{2}t_i^2 + \Phi(B_i))$, yielding $\max_{\text{CRT},\,\operatorname{diam}=2r+1} W(G) = (r+\frac{1}{2})n^2 - 2\sqrt{\nu_r}\,n^{3/2} + O_r(n)$ (beating trees by $+\frac{1}{4}n^2$) with universal Cauchy–Schwarz floor $\sqrt{\nu_r} \ge \sqrt{\mu_r} + \sqrt{r/2}$, exact equality $\nu_2 = 4$ & $\nu_3 = 27/2$ at $m^*=2$ (**uniquely breaking the $\mu_3=6$ tie** in favor of $(3,2)$ over $(4,3/2)$), and exact Pareto-DP $(\mu_r, \nu_r)$ through $r=11$.
2. **Universal Level-Wise Variational Sandwich for $\mu_r$:** Proved $\mu_r \ge (\sum_{k=1}^{r-1}\sqrt{k})^2 > \frac{4}{9}(r-1)^3$ for ALL $r\ge 2$ and arbitrary-degree skeletons (within $1.8\%\text{--}3.0\%$ of exact $\mu_r$ for $r=3\dots 13$) + explicit dyadic binary-tree upper bound $\limsup \mu_r/r^3 \le \frac{7+2\sqrt{7}}{27} \approx 0.45524$ (clean rational $u=3/8 \implies \frac{715}{1568} < 0.456$).
3. **Complete All-$d$ Classification of the $n=2d$ Cycle-vs-Tree Phase Transition:** Proved $\max_{|V(T)|=2d,\,\operatorname{diam}(T)=d} W(T) < W(C_{2d}) = d^3 \iff d = 7 \text{ or } d \ge 9$ via a 5-line Universal Linear-Duality Theorem + explicit 4-piece rational dual certificate ($G(1) = \frac{809}{400} > 2$, closing all even $d \ge 206$ and all odd $d \ge 251$ algebraically), 216 exact rational discrete dual certificates ($11 \le d \le 249$), exact DP ($d \le 13$), and exact continuum ODE ceiling $2(1+W_0(-e^{-3/2}))^2 \approx 0.97522\,d^3$.
4. **Complete All-$n$ Proof of Cambie's $d=5$ Tree-vs-Clique-Rooted-Tree Crossover:** Proved trees strictly win for $6\le n\le 19$, **exact tie $644 = 644$ at $n=20$**, and $K_3$-rooted trees strictly beat ALL trees for **every $n \ge 21$** via universal exact tree upper bound $\frac{9}{4}n^2 - 5n + 2 - 2(n-2)\sqrt{n-1}$ + explicit balanced $K_3$ witness + literally 0-axiom `decide` certificate for $n \le 24$.

## Artifacts & Verification
- Monograph: [`contributions/2026-12-01_wiener-extremal-clique-rooted-duality-and-thresholds/NOTE.md`](../contributions/2026-12-01_wiener-extremal-clique-rooted-duality-and-thresholds/NOTE.md)
- Verifier: [`contributions/2026-12-01_wiener-extremal-clique-rooted-duality-and-thresholds/src/verify_wiener_extremal_duality.py`](../contributions/2026-12-01_wiener-extremal-clique-rooted-duality-and-thresholds/src/verify_wiener_extremal_duality.py) (`OVERALL: ALL PASS`, SHA-256 `e2fd75defb48560316245d10fdad6cb6d978594e73306199b29acc736863909f`)
- Lean 4.36.0: [`contributions/2026-12-01_wiener-extremal-clique-rooted-duality-and-thresholds/lean/WienerExtremalDuality.lean`](../contributions/2026-12-01_wiener-extremal-clique-rooted-duality-and-thresholds/lean/WienerExtremalDuality.lean) (`-DwarningAsError=true`, `EXIT 0`, `0 sorry`, `0 warnings`, **`11/11` zero `Classical.choice`**, 3 literally 0-axiom).
