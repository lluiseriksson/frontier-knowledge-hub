# Rank-1 Tight Lower Bounds, Elimination of $\lambda_{(2)}(\boldsymbol{\Sigma})^{-4}$ Horizon Blow-Up, and $5^4$-vs-$42^4$ Constant Collapse for Muon (`arXiv:2611.41906`)

**Target preprint:** Y. Tao, B. Yu, D. Zou, and J. Zhang, *When and Why Muon Wins: A Complexity-Theoretic Separation from SGD*, `arXiv:2611.41906` (Nov 2026).  
**Author:** Lluis Eriksson (`editor@airr.science`) — CC-BY-4.0 (note), MIT (code & Lean 4).

---

## Summary of Strengthenings

The headline thesis of `arXiv:2611.41906` is that Muon achieves its maximum separation $m\chi(\boldsymbol{\Sigma}) = m^2 / \operatorname{erank}(\boldsymbol{\Sigma}) \to m^2$ over SGD/SGDM in the maximally spectrally concentrated regime $\operatorname{erank}(\boldsymbol{\Sigma}) \to 1$. Yet `Theorem 1` (`thm:muon-tight-complexity`), `Theorem 2` (`thm:muon_lower_infty`), `Theorem 4` (`thm:ssgd_lower_infty`), and `Lemma slb-lem-three` explicitly exclude $\operatorname{rank}(\boldsymbol{\Sigma}) = 1$ (requiring $\lambda_{(2)}(\boldsymbol{\Sigma}) > 0$), and their lower-bound horizon $T_{\mathrm{low},*} \ge \frac{\delta^4\|\boldsymbol{\Sigma}\|_*^2 L_*\Delta}{4\lambda_{(2)}(\boldsymbol{\Sigma})^4}$ diverges to $+\infty$ as $\operatorname{erank}(\boldsymbol{\Sigma}) \to 1^+$. Simultaneously, `Theorem 1`'s sample complexity carries $C_{\mathrm{Muon}} = 42^4 = 3{,}111{,}696$, `Theorem 2/4` carry $c_0 = 1/65{,}536$, and `Theorem 8` (SGDM) hardcodes $\beta = 1/2$ with $C = 4$.

We establish five exact, formally verified upgrades:

1. **Rank-1 Single-Coordinate Rotating-Gradient Construction (Removing $\operatorname{rank}(\boldsymbol{\Sigma}) \ge 2$ and the $\lambda_{(2)}(\boldsymbol{\Sigma})^{-4}$ Horizon Blow-Up):**
   - Replace the paper's basis with the orthonormal basis of $\mathbb{R}^3$:
     $$\mathbf{q}_0 = \frac{1}{\sqrt{3}}(1,1,1)^\top, \qquad \mathbf{q}_1 = \frac{1}{\sqrt{6}}(2,-1,-1)^\top, \qquad \mathbf{q}_2 = \frac{1}{\sqrt{2}}(0,1,-1)^\top,$$
     satisfying the exact single-coordinate lift $\mathbf{e}_1 = \frac{1}{\sqrt{3}}\mathbf{q}_0 + \sqrt{\frac{2}{3}}\,\mathbf{q}_1$.
   - Negating the oscillatory term in `slb-eq-three-function` gives $\nabla f_3(\mathbf{0}) = b\mathbf{q}_0 - \zeta\mathbf{q}_1$, so the unbiased single-coordinate initial oracle $\mathbf{g}_1 = \nabla f_3(\mathbf{0}) \pm \sqrt{\frac{3}{2}}\,\zeta\,\mathbf{e}_1$ (prob $1/2$ each) has coordinate variance $(\frac{3}{2}\zeta^2, 0, 0)$ — **zero noise on coordinates $i_2, i_3$**!
   - On the good event $\mathcal{E}_{\mathrm{init}}$ (prob $1/2$), $\mathbf{m}_{1,I} = \left(b + \frac{\zeta}{\sqrt{2}}\right)\mathbf{q}_0$, whose positive longitudinal impulse strictly reinforces the EMA drift: $m_{t,\parallel} = b + \beta^{t-1}\frac{\zeta}{\sqrt{2}} \ge b > 0$ for all $t \ge 1$, while $\mathbf{w}_t \in \mathbf{q}_0^\perp$ is unchanged.
   - **Consequence:** `Lemma slb-lem-three`, `Theorem 1`, `Theorem 2`, and `Theorem 4` now hold for **every** nonzero $\boldsymbol{\Sigma} \in \mathbb{S}_+^m$ (including $\operatorname{rank}(\boldsymbol{\Sigma}) = 1$, where $\operatorname{erank}(\boldsymbol{\Sigma}) = 1$ and the $m^2$ separation peaks), with non-diverging horizon
     $$T_{\mathrm{low},*}^{\mathrm{sharp}} = \max\left\{1,\; \frac{\|\boldsymbol{\Sigma}\|_*^2}{L_*\Delta},\; \frac{9\delta^4\|\boldsymbol{\Sigma}\|_*^2 L_*\Delta}{4\lambda_{(1)}(\boldsymbol{\Sigma})^4}\right\}.$$

2. **Exact 3-Line Frobenius Hessian Bound & `32.32×` Lower-Bound Constant Upgrade (`> 1.09 × 10^6×` in $c_0^4$):**
   - Exact transverse coordinate projection: for any $\mathbf{w} \perp \mathbf{q}_0$, $\max_{r \in \{1,2,3\}} |w_r| \le \sqrt{\frac{2}{3}}\|\mathbf{w}\|_2$ (exact defect $(w_2-w_3)^2 \ge 0$), cutting the longitudinal drift requirement from $b \ge 2\sqrt{3}\|\mathbf{w}_t\|_2$ to $b > \sqrt{2}\|\mathbf{w}_t\|_2$.
   - Exact law-of-cosines denominator $\sqrt{\alpha^2 + 4\beta\sin^2(\theta/2)} \ge \frac{9}{10}\theta$ (vs $\theta/2$) allows $b = \frac{2\alpha\zeta}{k\eta}$ (exact **$4\times$ smaller** than paper's $8\alpha\zeta/(k\eta)$, with positivity margin $2916 > 2400$).
   - Exact 3-line Frobenius identity $\|H_{\mathrm{osc}}(\mathbf{u})/\kappa\|_F^2 \le 3 + (s_z^2 - 2c_z^2)c_1^2 + (c_z^2 - 2s_z^2)c_2^2 \le 4$ (attained at equality!), proving $\|H_{\mathrm{osc}}\|_{\mathrm{op}} \le 2\kappa$ (exact **$2\times$ tighter** than paper's $4\kappa$).
   - With $\kappa = 1/7$, $C_{\mathrm{rot}} = 294$ (vs $1152$), $c = 1/39$ (vs $1/512$), $\delta = 1/13$ (vs $1/32$), and exact `Lemma slb-lem-scalar` variance $\frac{48}{\alpha}\zeta^2$ (vs $\frac{64}{\alpha}\zeta^2$), the lower-bound constant rises from $c_0 = \frac{1}{65{,}536}$ to
     $$c_0^{\mathrm{sharp}} = \frac{1}{2028} \qquad \left(\frac{16{,}384}{507} \approx 32.32\times \text{ larger rate};\quad > 1.09 \times 10^6\times \text{ larger } c_0^4\right).$$

3. **Parametric General-$M$ Two-State Markov Family (`Lemma slb-lem-scalar`):**
   - For any $M > 3$, states $\{+\zeta, -M\zeta\}$ with $q = \frac{2\alpha}{M+1}$, $r = \frac{(M-1)\alpha}{M+1}$, $\rho = \frac{1-q}{1-r} > 1$ yield exact conditional unbiasedness, survival $\ge \frac{M-3}{M+1}$, and exact max variance $\frac{M^2-1}{\alpha}\zeta^2 - (M-1)^2\zeta^2 < \frac{M^2-1}{\alpha}\zeta^2$. At $M = 7$ this sharpens `8*zeta` to `sqrt(48)*zeta`, and $M = 6$ strictly beats $M = 7$ in squared survival-to-noise ratio ($\frac{9}{1715} > \frac{1}{192}$, i.e., $1728 > 1715$).

4. **`Theorem 1` Muon Upper Bound & Sample-Complexity Collapse (`42^4 = 3,111,696` $\to$ `30` / `5^4 = 625`):**
   - Tightening `Lemma 3` (`lem:upper-geometric-truncation`) from $\frac{3GH}{\alpha} + \frac{2qH^2}{\alpha^2}$ to $\frac{G(H+1+\alpha)}{\alpha} + \frac{q H(H+\alpha)}{2\alpha^2}$ (up to $4\times$ smaller quadratic term), fixing Case 2's $2\times$ noise double-counting at $\beta = 0$, and tuning $\alpha = \min\{1, 2\sqrt{L_*\Delta}/(\|\boldsymbol{\Sigma}\|_*\sqrt{T})\}$, $\eta = \sqrt{2\Delta\alpha/((4-3\alpha)L_*T)}$ yields the **exact universal polynomial bound**
     $$(32 - 26\alpha + 3\alpha^2)^2 - 64(4-3\alpha)(2-\alpha)^2 = \alpha(128 - 156\alpha + 36\alpha^2 + 9\alpha^3) \ge 17\alpha \ge 0 \qquad \forall \alpha \in [0, 1],$$
     proving that the main rate is $\le 4\, q_*$ for **all** $\alpha \in (0, 1]$ (asymptotic constant `4` vs `21`, $4^4 = 256$ vs $42^4 = 3{,}111{,}696$: **`12,155×` smaller**).
   - Exploiting mutual exclusivity of Cases 1–3 and the startup decay $\frac{H_*}{\sqrt{\alpha T}} \le \frac{1}{\sqrt{2}\,C_2^{1/4}}$ under the paper's **exact same** accuracy condition $\epsilon \le \sqrt{L_*\Delta}/H_*$, the non-asymptotic sample complexity collapses via $128 < 144$ and $450 < 576$ to:
     $$T = \left\lceil 30\,\frac{L_*\Delta}{\epsilon^2} + 5^4\,\frac{\|\boldsymbol{\Sigma}\|_*^2 L_*\Delta}{\epsilon^4}\right\rceil = \left\lceil 30\,\frac{L_*\Delta}{\epsilon^2} + 625\,\frac{\|\boldsymbol{\Sigma}\|_*^2 L_*\Delta}{\epsilon^4}\right\rceil$$
     (`103,723×` smaller deterministic constant, `4,978.7×` smaller stochastic constant vs `42^4 = 3,111,696`; pure noiseless $\boldsymbol{\Sigma} = \mathbf{0}$ drops from $3\sqrt{L_*\Delta/T}$ to exact $\sqrt{2}\sqrt{L_*\Delta/T}$, `4.5×` fewer steps).

5. **`Theorem 8` SGDM General-$\beta$ Virtual-Iterate Lyapunov & Sharp Rate Upgrade:**
   - Extending the virtual iterate $U_t = \frac{\beta}{1-\beta}\eta\mathbf{M}_{t-1}$, $Z_t = \mathbf{W}_t - U_t$ to arbitrary $\beta \in [0, 1)$ with $\lambda = \frac{1}{2\beta(1-\beta)}$ yields the exact variance coefficient $v_c(\beta) = \frac{1}{2(1-\beta)}$. At $\beta = 1/2$, keeping $t = 1$ and $t \ge 2$ separate with $L_*\eta \le 1/3$ collapses the stochastic sample-complexity constant from $4^4 = 256$ to $12$ (**`64/3 = 21.33×` smaller**; at $\beta = 0$, exact $\sqrt{2}$ vs $4$, **`64×` smaller**).

---

## Verification Artifacts

- **Exact-$\mathbb{Q}$ zero-float Python verifier:** [`src/verify_muon_rank1_sharp.py`](src/verify_muon_rank1_sharp.py) — pure stdlib (`AST 0/0/0`, `python -W error`, `OVERALL: ALL PASS`, `SHA256-16: 99cd4d57256fa049`).
- **Lean 4.36.0 formalization:** [`lean/MuonRank1Sharp.lean`](lean/MuonRank1Sharp.lean) — zero external dependencies, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** across all 8 headline theorems (3 completely axiom-free!).

---

## Scope & Attribution

All original problem formulations, minimax separation architecture, diagonal matrix-to-vector embedding (`Lemma lem:matrix-diagonal-embedding`), two-state Markov framework (`Lemma slb-lem-scalar`), and rotating-gradient mechanism (`Lemma slb-lem-three`) are due to Tao–Yu–Zou–Zhang (`arXiv:2611.41906`). Our rank-1 construction still requires $d = m \ge 3$ ambient dimensions (using coordinates $i_2, i_3$ with zero noise); proving or refuting a matching $d = 2$ lower bound remains open.
