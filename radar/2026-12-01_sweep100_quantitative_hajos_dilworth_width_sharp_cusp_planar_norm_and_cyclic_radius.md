# Radar Sweep #100 — Quantitative Hajós Theory: Dilworth-Width Identity $c(P_\Lambda) = w(P_\Lambda)$, Exponentially Sharper Cusp Bound, Exact Planar Contact Norm Constants, & $2^n$-Volume Cyclic Overlap Extension (`arXiv:2611.38251`)

- **Date:** 2026-12-01
- **Source:** Domenico Frijio, *"Quantitative Hajós Theory and Sharp Stability of Lattice Cube Tilings"* (`arXiv:2611.38251`)
- **Contribution:** #113 (`contributions/2026-12-01_quantitative-hajos-dilworth-width-sharp-cusp-planar-norm-and-cyclic-radius/`)
- **Opportunity ID:** `OPP-2026-12-01-122`
- **Target Public Repos:** `lluiseriksson/frontier-knowledge-hub`, `lluiseriksson/universal-spectral-bounds`

## Key Verified Results
1. **Dilworth–Hajós Identity $c(P_\Lambda) = w(P_\Lambda)$ & Global Uniqueness of the $1/n$ Singularity:** Proves tail and head sets of every rooted $P$-circuit are antichains, establishing $c(P_\Lambda) = w(P_\Lambda)$ (computable in $O(n^{2.5})$ despite $|\operatorname{LinExt}(P)|$ being $\#P$-complete) and proving $\mathbb{Z}^n$ is the **unique** lattice in $\mathcal{T}_n$ with exponent $1/n$ (on every compact subset of $\mathcal{T}_n \setminus \{\mathbb{Z}^n\}$, local exponent improves to $\ge 1/(n-1)$).
2. **Exponentially Sharper Asymptotically Exact Cusp Bound:** Proves $\mathcal{E}_n(\Lambda) \ge \frac{2}{(n+1)\lambda_\infty(\Lambda)} - 1$ for all $n \ge 1$ via constructive trapezoid-convexity inequality $2(b^{n+1}-a^{n+1}) \le (n+1)(b-a)(a^n+b^n)$, improving Frijio's `Theorem thm:proper` by the exponential factor $\frac{2^{n+1}}{n+1}$ (`>99,864x` at $n=20$) and sharpening Mahler's sublevel radius to $\frac{2}{(n+1)(R+1)}$.
3. **Exact Closed-Form Planar Contact Norm Constants (`Lemma lem:planar-norm`):** Proves $\min_{\|v\|_\infty=1}\Phi_x(v) = x(1-x)$ and $\min_{\|v\|_1=1}\Phi_x(v) = \frac{x(1-x)}{1+x}$ for all $x \in (0, 1)$, attained sharply at $(0, \mp x, \pm 1)$.
4. **$2^n$-Volume Domain Extension of `Theorem thm:cyclic-overlap` ($\frac{1}{4} \to \frac{1}{2}$) & Exact $2^{-1/n}$ Breakdown Threshold:** Extends $\Delta_n(B_n(q)) = 2|p(q)|(1-\prod_{i=1}^{n-1}|q_i|)$ to all $\max_i|q_i| \le \frac{1}{2}$ for every $n \ge 2$, and identifies the exact sharp breakdown threshold $t_*^{(n)} = 2^{-1/n}$ on $\delta = -t^n < 0$ ($n \ge 3$) via $k = (0, \dots, 0, -1, 2)$.

## Verification Artifacts
- Exact Python verifier: `OVERALL: ALL PASS`, SHA-256 `0c2c73581f9c27d86e23564d7112cfa76722ed884d71a68bc2a63d367c745981`
- Lean 4.36.0 (`QuantitativeHajosSharp.lean`): `10/10` theorems, `EXIT 0` (`3.07s`), `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** (`3` literally 0-axiom + `1` `[propext]`-only)
