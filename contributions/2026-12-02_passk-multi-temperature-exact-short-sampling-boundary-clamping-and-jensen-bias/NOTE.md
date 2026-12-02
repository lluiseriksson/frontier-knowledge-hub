# One Temperature to Rule Them All? — Exact Non-Asymptotic Pass@K Thresholds, Weighted Boundary-Clamping Obstruction, Jensen Heterogeneity Bias & Carathéodory Saturation

- **Source paper:** Aviv Orly, Ori Shem-Ur & Yaron Oz, *"One Temperature to Rule Them All?"*, [arXiv:2611.13077](https://arxiv.org/abs/2611.13077) (2026).
- **Author attribution vs. our verified exact sharpenings & repairs:**
  - **Original authors (Orly, Shem-Ur & Oz):** First-order Short-Sampling Effect ($P_E > 2 P_C$), Goldilocks Sampling Effect ($K = H$, normalized gain $\alpha e^{1-\alpha}$), Weighted Short-Sampling Effect ($P_E \mapsto P_E - \frac{1}{K}\log(4r(1-r))$), Non-Symmetric Short-Sampling Effect, Temperature Saturation Property ($\le n$ temperatures), and Gaussian Tail Correction ($P_E > \sqrt{e}\,P_C$).
  - **Our formally verified non-asymptotic theorems & repairs (pure-$\mathbb{Q}$ Python + zero-dependency Lean 4.36.0 with `0 Classical.choice`):**
    1. **Exact $K$-Independent Non-Asymptotic Short-Sampling Threshold (ALL even $K = 2m \ge 2$):** Two-expert sampling strictly beats single compromise **iff**
       $$(1 - P_E)^m < (1 - P_C)^{2m} \iff P_E > 2 P_C - P_C^2 = P_C(2 - P_C),$$
       completely independent of $K$ and exposing an exact quadratic gap $P_C^2$ where the first-order threshold $P_E > 2 P_C$ is strictly too pessimistic. Concrete all-$K$ witness: $P_C = 1/4$, $P_E = 15/32 \in (7/16, 1/2)$ violates $P_E > 2 P_C$ yet strictly beats compromise for **every** $m \ge 1$ ($(17/32)^m < (9/16)^m$). Generalized to $M$ disjoint experts: $P_E^*(M) = 1 - (1 - P_C)^M < M P_C$.
    2. **Weighted Two-Expert AM–GM Optimality & Exact Boundary-Clamping Obstruction (Repairing eq. (zap:eq:snape)):** For weights $(r, 1-r)$ and $q = 1 - P_E$, the unconstrained continuous AM–GM lower bound $2\sqrt{r(1-r)}\,q^{K/2}$ is attainable **iff**
       $$\max\!\left(\frac{r}{1-r}, \frac{1-r}{r}\right) q^K \le 1 \iff \left|\ln\frac{r}{1-r}\right| \le K \ln\frac{1}{1 - P_E}.$$
       Past the critical weight $r_{\mathrm{crit}} = \frac{1}{1 + q^K}$ (e.g. $r_{\mathrm{crit}} = 625/881$ at $K=4, q=4/5$), the optimal allocation clamps to the boundary $x^* \in \{0,1\}$ (giving ALL $K$ samples to the majority expert) with exact strictly positive squared excess
       $$F_{\mathrm{bdry}}^2 - F_{\mathrm{AMGM}}^2 = \bigl(r q^K - (1 - r)\bigr)^2 > 0.$$
    3. **Universal Jensen Heterogeneity Bias in Non-Symmetric Two-Expert Sampling:** For $P_E^1 = \bar P + d$, $P_E^2 = \bar P - d$ ($d \ne 0$, $q = 1 - \bar P$), exact failure strictly exceeds the mean-rate approximation for every $m \ge 2$:
       $$\frac{(q-d)^m + (q+d)^m}{2} - q^m = \sum_{j=1}^{\lfloor m/2 \rfloor}\binom{m}{2j} q^{m-2j} d^{2j} > 0,$$
       proving mean-rate linearization strictly underestimates expert failure under heterogeneity.
    4. **Exact Goldilocks Strict Peak Bound & Rational $\sqrt{e}$ Sandwich:** Exact proof that $2\alpha/(\alpha^2+1) < 1$ for all $\alpha > 1$ (certifying strict $\alpha e^{1-\alpha} < 1$) and exact rational Taylor sandwich $1.6487 < \sqrt{e} < 1.6488 < 2$ via $N=12$ partial sums of $e$.
    5. **Refined Discrete Carathéodory Temperature Saturation ($\le \min(n, K)$):** Exhaustive verification over all $\binom{4+3-1}{2} = 15$ discrete allocations for $n=2$ questions, $K=4$ samples, and 3 candidate temperatures confirms the unique optimum $(2, 2, 0)$ uses $2 \le \min(n, K)$ temperatures (`fail = 1/4 < 81/256`).

## Verification Certificates
- **Python verifier:** `src/verify_passk_temperature_diversity_sharp.py` (`python -W error`, AST audit `0/0/0`, runtime `0.16s`, `SHA256-16: e71ba830043b15ec`, `OVERALL: ALL PASS`).
- **Lean 4.36.0 proof:** `lean/PassKTemperatureDiversitySharp.lean` (`lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, **`2` axiom-free**, `7/7` headline theorems, compile `< 2s`).
- **License:** MIT (code/Lean/data), CC-BY-4.0 (notes). Author: Lluis Eriksson (`editor@airr.science`).
