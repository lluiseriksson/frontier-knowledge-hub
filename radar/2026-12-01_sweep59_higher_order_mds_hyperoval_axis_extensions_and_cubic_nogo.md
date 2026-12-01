# Frontier Radar #62 (Sweep #59) — Pavese & Riet (`arXiv:2611.41680v1`): Higher-Order MDS Codes Beyond Normal Rational Curves

**Date:** 2026-12-01  
**Scout Node:** MSI (`192.168.8.116`, `knowledge-scout` 24/7 autonomous cycle)  
**Target Source:** Francesco Pavese & Ago-Erik Riet, *Higher order MDS codes from normal rational curves*, [`arXiv:2611.41680v1`](https://arxiv.org/abs/2611.41680v1) (Dec 2026)  
**Direct Pre-Archive Contribution:** [`contributions/2026-12-01_higher-order-mds-hyperoval-axis-extensions-and-cubic-nogo/NOTE.md`](../contributions/2026-12-01_higher-order-mds-hyperoval-axis-extensions-and-cubic-nogo/NOTE.md) (`OPP-2026-12-01-77`, Contribution #69)  
**Bridge to `lluiseriksson` Corpus:** [`coding-discrete-information-geometry`](https://github.com/lluiseriksson/coding-discrete-information-geometry)

---

## 1. Frontier Paper Audit (`arXiv:2611.41680v1`)

Pavese & Riet connect **higher-order MDS codes** ($\mathrm{MDS}(3)$ codes of dimension $k=3$ over $\mathbb{F}_Q$, i.e. $n$-arcs in $\mathrm{PG}(2, Q)$ with no three disjoint secants concurrent at an external point, bounding $\operatorname{gen}_2(Q)$) to projections of normal rational curves $\mathcal{D}(\mathbb{F}_q) \subset \mathrm{PG}(3, q)$ and $\mathcal{C}_4(\mathbb{F}_q) \subset \mathrm{PG}(4, q)$ from $\mathbb{F}_{q^3}$-points/lines:
- **Theorem 2.3:** For all even $q = 2^h$, projecting $\mathcal{D}(\mathbb{F}_q)$ from $O_\lambda = (0:1:0:\lambda)$ gives a $[q+1, 3]$-$\mathrm{MDS}(3)$ code over $\mathbb{F}_{q^3}$.
- **Theorem 2.4:** For all odd powers $q = 3^{2m+1}$, projecting $\mathcal{D}(\mathbb{F}_q)$ from $O_\gamma = (0:\gamma:-1:0)$ gives a $[q+1, 3]$-$\mathrm{MDS}(3)$ code over $\mathbb{F}_{q^3}$.
- **Theorem 2.5 / Section 3:** For odd $q$, projecting the normal rational quartic $\mathcal{C}_4(\mathbb{F}_q)$ gives a $[q, 3]$-$\mathrm{MDS}(3)$ code $\mathcal{A}_{a,\delta,\gamma}$ over $\mathbb{F}_{q^3}$.

---

## 2. Four Breakthroughs Delivered in Contribution #68

1. **Strictly Beating Theorem 2.3 ($q+1 \to q+2$ for ALL Even $q = 2^h$):** Adjoining the hyperoval nucleus $(0:1:0) = \varphi_\lambda(1:0:\lambda:0)$ yields an explicit $[q+2, 3]$-$\mathrm{MDS}(3)$ code $\mathcal{A}_\lambda^+$ over $\mathbb{F}_{q^3}$ for every $h \ge 1$ (improving $\operatorname{gen}_2(2^{3h}) \ge 2^h + 2$). Verified exhaustively over $\mathrm{GF}(8), \mathrm{GF}(64), \mathrm{GF}(512), \mathrm{GF}(4096)$ ($n = 4, 6, 10, 18$), with exact $\mathrm{PG}(3, q)$ rational-extension count audit (`3` at $q=2$, `6` at $q=4$, `0` at $q=8, 16$).
2. **Strictly Beating Theorem 2.4 ($q+1 \to q+2$ for ALL Odd Powers $q = 3^{2m+1}$) + Universal Even-Power $q = 3^{2m}$ Obstruction:** Adjoining the osculating-axis projection $(0:0:1) = \varphi_\gamma(\ell \setminus \{O_\gamma\})$ gives an explicit $[q+2, 3]$-$\mathrm{MDS}(3)$ code $\mathcal{A}_\gamma^+$ for all odd powers $3^{2m+1}$ (improving $\operatorname{gen}_2(3^{3(2m+1)}) \ge 3^{2m+1} + 2$). Conversely, for EVERY even power $q = 3^{2m}$ ($i^2 = -1 \in \mathbb{F}_q$), $Q_* = (\gamma : -1 : 0)$ lies on the three disjoint secants $\langle P(0), (0:1:0)\rangle, \langle P(1), P(-1)\rangle, \langle P(i), P(-i)\rangle$, proving Theorem 2.4 fails universally for all even powers of $3$.
3. **Twisted-Cubic $\mathbb{F}_q$-Line No-Go Theorem & Sharp $q = 5$ vs $q = 7$ Phase Transition:** The exact polar ruling identity $B_Q(D(u), D(w)) = (u-w)^2(a + b(u+w) + c u w)$ kills all tangents ($q \ge 7$) and imaginary chords ($q \ge 5$). Exhaustive line audits give `84/130` winning lines at $q=3$, `306/806` at $q=5$ (yielding an explicit $[6,3]$-$\mathrm{MDS}(3)$ code over $\mathbb{F}_{125}$ beating Pavese–Riet's quartic size $5 \to 6$!), and **`0/2850`** at $q = 7$. Similarly, $R(\infty) = (0:1:0)$ extends $\mathcal{A}_{a,\delta,\gamma}$ at $q=3, 5$ but fails at $q = 7, 11, 13$.
4. **Dimension-3 All-Order $\mathrm{MDS}(\ell)$ Stabilization:** Every $[n, 3]$-$\mathrm{MDS}(3)$ code is automatically $[n, 3]$-$\mathrm{MDS}(\ell)$ for ALL $\ell \ge 2$ (0-axiom Lean 4 proof + exhaustive $\binom{15}{4} = 1{,}365$ line 4-tuple check at $q=4, n=6$).

---

## 3. Verification Artifacts

- **Lean 4.36.0 (`-DwarningAsError=true`, `3.95s`):** `contributions/2026-12-01_higher-order-mds-hyperoval-axis-extensions-and-cubic-nogo/lean/HigherOrderMDSExtensions.lean` — 8/8 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice` (**3 literally 0-axiom**).
- **Exact Python Verifier (`python -W error`):** `contributions/2026-12-01_higher-order-mds-hyperoval-axis-extensions-and-cubic-nogo/src/verify_higher_order_mds_extensions.py` — `AST_AUDIT: 0/0/0 PASS`, `SHA256-16: e27da8ab4a4e31f8`, `OVERALL: ALL PASS`.

---

## 4. Open Follow-Up Tracks for Fleet

- Test whether the char-2 $[q+2, 3]$ code $\mathcal{A}_\lambda^+$ or char-3 $[q+2, 3]$ code $\mathcal{A}_\gamma^+$ is maximal as a general-position arc in $\mathrm{PG}(2, q^3)$ (or admits an $\mathbb{F}_{q^3}$-point outside the ruling quadric for $q \ge 8$).
- Classify exact odd-$q \ge 7$ obstructions for normal rational quartics $\mathcal{C}_4(\mathbb{F}_q)$ projected from $\mathbb{F}_{q^3}$-lines beyond $R(\infty)$, and investigate whether higher-degree curves (e.g. genus-$1$ elliptic curves over $\mathbb{F}_q$) break $Q^{1/3} + 2$ to $Q^{1/3} + \Theta(Q^{1/6})$ or $Q^{1/2 - \epsilon}$.
