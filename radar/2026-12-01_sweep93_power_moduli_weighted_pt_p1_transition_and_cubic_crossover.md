# Radar Sweep #93 — Power Moduli & Sharp Hybrid Matrix Triangle Inequalities (`arXiv:2611.39002`)

- **Date:** 2026-12-01
- **Source:** Mohammad Alakhrass, *"Power Moduli and Sharp Hybrid Matrix Triangle Inequalities"* (`arXiv:2611.39002`)
- **Contribution:** #106 (`contributions/2026-12-01_power-moduli-weighted-pt-p1-transition-and-cubic-crossover/`)
- **Opportunity ID:** `OPP-2026-12-01-114`
- **Target Public Repos:** `lluiseriksson/frontier-knowledge-hub`, `lluiseriksson/universal-spectral-bounds`

## Key Verified Results
1. **Weighted $(p, t)$-Family & Unique AM–GM Optimality of $t = 1/2$:** Sharp hybrid triangle inequality for $|A|_{p,t} = (t|A|^p + (1-t)|A^*|^p)^{1/p}$ with constant $(t(1-t))^{-1/(2p)}$, attained sharply on $E_{12}$ for every $(p, t) \in [1,\infty]\times(0,1)$, proving $t = 1/2$ is the unique minimizer.
2. **Explosive Phase Transition at $p = 1$:** Exact Schur-complement criterion $\Phi_p(c) = \frac{(1+c)^{1-1/p} + (1-c)^{1-1/p}}{2} \le 1$ on rank-1 partial isometries $A_c = uv^*$. For every $0 < p < 1$, $\Phi_p(c) > 1$ ($\Phi_{1/2}(c) = \frac{1}{1-c^2}$) and $\Phi_p(c) \to +\infty$ as $c \to 1^-$, proving no finite constant $C(p) < \infty$ works on $M_2(\mathbb{C})$.
3. **Optimal Exponent $p^*(c) > 2$ & Exact Cubic Crossover $s^3 - s - 2 = 0$:** Exact even Taylor expansion ($[c^2]=0$, $[c^4]=\frac{1}{24}$, $[c^6]=\frac{31}{960}$, all $[c^{2m}]>0$ for $m\ge 2$) proves $p^*(c) > 2$ with $\lim_{c\to 0^+} p^*(c) = 2$. The crossing $g_c(4) = g_c(2)$ factors identically as $(s-2)(s^3-s-2)=0$, giving $s^* \in (\frac{15213}{10000}, \frac{15214}{10000})$ and $c^*_{2,4} \in (\frac{9875}{10000}, \frac{9876}{10000})$, with pure-integer certificates for both $g_{1/2}(2) < g_{1/2}(4)$ and the strict reversal $g_{99/100}(4) < g_{99/100}(2)$ & $g_{999/1000}(4) < g_{999/1000}(2)$.
4. **Exact Schatten-$p$ Identity & Sharp Two-Sided $(p, q)$-Chain:** $\||A|_p\|_{S_p} = \|A\|_{S_p}$ identically for all $A \in M_n(\mathbb{C})$ and $p > 0$ (exposing exact $2^{1/p}$ slack in `Corollary cor:singular-values` at $m = 1$), plus $|A|_p \le |A|_q$ in Loewner order and $\||A|_q\| \le 2^{1/p - 1/q}\||A|_p\|$ in every unitarily invariant norm (sharp on $E_{12}$).

## Verification Artifacts
- Exact Python verifier: `OVERALL: ALL PASS`, SHA-256 `b3a297e32c4032422c2b82c8a13fb0e7af24d8ac7f1c0fc699f60249fd645caa`
- Lean 4.36.0 (`PowerModuliHybridSharp.lean`): `10/10` theorems, `EXIT 0` (`4.03s`), `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** (`3` literally 0-axiom)
