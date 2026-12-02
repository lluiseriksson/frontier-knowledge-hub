# Radar Sweep #220 — S-T Transversal Games: Complete Empty-Core Least-Core = Pre-Least-Core Characterization, Sharp Deficit Bounds & Nonempty-Core Nucleolus Caps (`arXiv:2611.41118`)

- **Date (UTC):** 2026-12-02
- **Contribution:** `#198` ([`contributions/2026-12-02_st_transversal_empty_core_sharp/NOTE.md`](../contributions/2026-12-02_st_transversal_empty_core_sharp/NOTE.md))
- **Opportunity ID:** `OPP-2026-12-02-244`
- **Target Paper:** Pengfei Liu, Han Xiao, Qizhi Fang, *"The Core and the Nucleolus of $S$-$T$ Transversal Games"* (`arXiv:2611.41118`)
- **Verification:** `python -W error contributions/2026-12-02_st_transversal_empty_core_sharp/src/verify_st_transversal_empty_core_sharp.py` -> `OVERALL: ALL PASS` (SHA-256 `0117399c8110afc0081abde85b6de7d1f8f2d951bee041ec9a6fac1d526b800d`)
- **Lean 4.36.0:** `lean -DwarningAsError=true contributions/2026-12-02_st_transversal_empty_core_sharp/lean/STTransversalEmptyCoreSharp.lean` -> `EXIT=0` (`14/14` theorems, `2/14` 0-axiom, `1/14` `[propext]`-only, `0 sorry`, `0 warnings`, **`0 Classical.choice`**; unbroken **`782/782`** streak)

## Key Advances Delivered
1. **Unconditional Resolution of the Paper's Open Empty-Core Regime ($\rho > k = \lfloor \rho \rfloor \ge 1$):** Using Edmonds' matroid intersection polytope integrality on the dual $k$-union graphic matroids $\mathcal{M}_S^* = (M(H_S)^k)^*$ and $\mathcal{M}_T^* = (M(H_T)^k)^*$ and exact normal-cone slack characterization at $w_0 = (1 - k/\rho)\mathbf{1}_E \in (0,1)^E$, we prove unconditionally (with OR without $x \ge 0$):
   $$\varepsilon_1 = \varepsilon_1^{\mathrm{pre}} = k\left(\frac{k}{\rho} - 1\right) = -\frac{k(\rho - k)}{\rho}, \qquad \mathcal{PL}_1 = X_1 = \frac{k}{\rho} Y^* = \operatorname{conv}\left\{\frac{k}{|D(\mathcal{W})|}\chi^{D(\mathcal{W})} : |D(\mathcal{W})| = \rho|\mathcal{W}|\right\},$$
   giving polynomial-time empty-core least-core membership via one weighted matroid intersection ($x(B) \ge k/\rho$) and closed-form empty-core nucleolus whenever $Y^*$ is a singleton.
2. **Sharp Empty-Core Deficit Bounds:** For $\rho = (qk+r)/q$ in lowest terms ($q \ge 2, 1 \le r \le q-1$), $-1 < -\frac{n-2}{n-1} < -\frac{k(q-1)}{qk+q-1} \le \varepsilon_1 \le -\frac{k}{qk+1} < 0$ (verified across `5,970` exact $(k,q,r)$ triples).
3. **Lowest-Terms Support Divisibility & Strict Payoff Cap:** $q \mid |\mathcal{W}|$, $p \mid |D(\mathcal{W})|$, $|D(\mathcal{W})| \ge p = q\rho$, forcing every empty-core vertex payoff $x_e \le k/p < 1/q \le 1/2$.
4. **Nonempty-Core Active-Block Divisibility & Second-Stage Caps:** $k \mid |Q|$, $|Q| \ge k$, yielding $\varepsilon_2 \le \frac{2}{b_S+b_T}$ (sharp on `ex:prism`, $\varepsilon_2=1/6$) and $k\ell(\ell+1) \le 2\sum_e h_e$.
