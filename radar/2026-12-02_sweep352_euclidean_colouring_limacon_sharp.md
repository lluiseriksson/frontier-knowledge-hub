# Sweep #352 — Exact Limaçon Volume, Gosper Telescoping, Universal $m_1(\mathbb{R}^d)$ Doubling ($2\times$), & $6.83\times$/$14.79\times$ $\chi(\mathbb{R}^d)$ Collapse (`arXiv:2612.00608`)

- **Source:** James Davies, *"Colouring Euclidean spaces"*, `arXiv:2612.00608` (Dec 2026)
- **Contribution:** [`contributions/2026-12-02_euclidean_colouring_limacon_sharp/NOTE.md`](../contributions/2026-12-02_euclidean_colouring_limacon_sharp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-02-380`
- **Highlights:**
  1. Exact $d$-dimensional limaçon volume polynomial $f_d(w) = \sum c_{d,k} w^k$, 2-step recurrence $L_{d+2}/L_d = \frac{27}{16} + \frac{15}{4(4d^2-1)} \implies V_d(1/2) < \frac{2\sqrt{2}}{3} v_d (3\sqrt{3}/4)^d$ ($\forall d \ge 2$), exact Gosper telescoping $\sum_{j=0}^k (6j-d)c_{d,j} = -\frac{(d-2k)(d-2k-1)}{d-1} c_{d,k}$, and 3-line one-sign-change proof of $V_d(t/2) \le V_d(1/2)((2+t^2)/3)^{d/2}$ ($\forall d \ge 2, t \in [0,1]$).
  2. Exact universal doubling $m_1(\mathbb{R}^d) \ge \frac{1}{2}(2/(3\sqrt{3}))^d$ for ALL $d \ge 2$ ($2.00\times$ Davies's $\frac{1}{4}$; exact $\frac{2}{27}$ at $d=2$) and asymptotic $C_{\mathrm{rad}} = \frac{9}{4\sqrt{2}} L^* e^{-L^*} \in (0.540931, 0.540974)$ ($2.1637\times$ Davies).
  3. Unconditional 5-line Two-Stage Ball-Cleanup Covering (using $B(s,1/2)+2\mathbb{Z}^d$ in Stage 2) collapsing $\chi(\mathbb{R}^d)$ from Davies's $41\,d\ln d\,(3\sqrt{3}/2)^d$ to $\le 6\,d\ln d\,(3\sqrt{3}/2)^d$ for ALL $d \ge 2$ ($6.83\times$) and $\le (2.7730 + o(1))\,d\ln d\,(3\sqrt{3}/2)^d$ asymptotically ($14.79\times$).
  4. Exact completing-the-square sharpening ($3\times$ smaller $\varepsilon$-loss, exact gap $\frac{9}{2}\varepsilon$) and global optimality factorization of $\alpha = 3/2$.
- **Verification:** Zero-float Python (`OVERALL: ALL PASS`, SHA-256 `49bd7cbe7c10f12e`) + Lean 4.36.0 (`20/20`, `3.10s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `2` axiom-free, `3` `[propext]`-only).
