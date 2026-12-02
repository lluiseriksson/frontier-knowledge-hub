# Sweep #328 — Dimers and n-Valued Groups: Exact Zero-Cancellation Lucas-Tribonacci Exponential Sharpening of Prop 8.2 (<= 2*(37/20)^r), Pure-Z Newton-Girard Audit (n=2..8) & Thm 8.1 Bounds (`arXiv:2612.02364`)

- **Date (UTC):** 2026-12-02T14:08:38Z
- **Original author(s):** Mikhail Kornev ([arXiv:2612.02364](https://arxiv.org/abs/2612.02364))
- **Contribution:** `contributions/2026-12-02_dimers-n-valued-groups-lucas-tribonacci-sharpening-and-pure-z-audit` (#309)
- **Verification:** Python `0/0/0` (`34206233aea332d0`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `2` axiom-free)
- **Key verified results:**
  - **Exact Zero-Cancellation Lucas–Tribonacci Sharpening of Prop 8.2:** proves via Waring sign-uniformity (every $e_1^i e_2^j e_3^k$ in $\pi_r$ has sign $(-1)^j$) that Newton's recurrence has zero cancellation in elementary symmetric coordinates, so $\|\pi_r\|_{1,e} = L_r^{(3)} \le 2(37/20)^r$ (asymptotic base $\tau_3 \approx 1.8393 < 2$, proved for ALL $r \ge 1$ in Lean 4!), exponentially sharpening Prop 8.2's $2^{n+1} Z_n$ bound.
  - **From-Scratch Pure-$\mathbb{Z}$ Newton–Girard Audit ($n = 2..8$):** constructs $p_n, P_n$ over $\mathbb{Z}$ without floats or roots, certifying Bardakov–Kozlovskaya Conj 3.3(2), toroidal Kasteleyn quadratic spin signs $(-1)^{jk+(n+1)j+k}$, balanced maxima, strict log-concave arcs, and strict first-coefficient dominance.
  - **Zero-Axiom Theorem 8.1 Analytic Audit:** certifies $41/128$, exact rational evaluation $G_{\mathrm{ub}} = 21/116 < 1/5$, $(3/2)e^{1/5} < 2$, and $129/320 < 842/1215 < \ln 2$.
