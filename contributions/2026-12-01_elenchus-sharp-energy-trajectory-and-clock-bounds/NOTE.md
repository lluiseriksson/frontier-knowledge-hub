# Exact $2\times$ Energy–Certificate & Quartic AM–GM Upgrades, $2.90\times$ Tighter Trajectory Radius, and Sharp Clock-Progress Bounds for `ELENCHUS`

- **Target paper:** Ilya Kuruzov, Alexander Vyguzov, Ivan Dorofeev, & Alexander Gasnikov, *Universal Restart-Free Proximal Acceleration with Upper and Lower Curvature Adaptation*, `arXiv:2611.41731` (Nov 2026)
- **Author:** Lluis Eriksson (`editor@airr.science`)
- **License:** CC-BY-4.0 (this note); MIT (verification script and Lean 4 kernel)
- **Status:** Machine-verified — zero-float exact-$\mathbb{Q}$ Python verifier (`AST 0/0/0`) and zero-dependency / zero-`Classical.choice` Lean 4.36.0 kernel (`lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `1` axiom-free)

---

## Executive Summary

`arXiv:2611.41731` introduces `ELENCHUS`, a restart-free universal proximal-gradient algorithm adapting simultaneously to unknown upper and lower curvature along a single trajectory. Auditing its proof architecture yields **four unconditional constant sharpenings** (requiring zero algorithmic changes) plus one exact minimality barrier:

1. **Exact Optimal-Young $2\times$ Upgrade & 1D Quadratic Tightness for `Lemma 2` (`lem:energy-cert`):**
   - `Lemma 2` bounds $\mathcal{E}(y, v, \gamma) \le 2(1+\gamma/\mu_f)(1+\sigma/\mu_f)\Cert_\sigma(y, v, \gamma, \ell)$ by fixing Young parameter $\eta = 1$ and multiplying the unattenuated momentum term $\frac{\gamma}{2}\|v - y\|^2$ by $s = 1 + \sigma/\mu_f$.
   - Writing $a = \gamma/\mu_f$, $s = 1 + \sigma/\mu_f$, and optimizing $\|v - x^*\|^2 \le (1 + \eta)\|y - x^*\|^2 + (1 + \eta^{-1})\|v - y\|^2$ over $\eta > 0$ yields the **exact sharp constant**
     $$C^*(a, s) \;=\; \frac{1 + s(1 + a) + \sqrt{(s(1 + a) - 1)^2 + 4sa}}{2} \;<\; s(1 + a) + 1 \;<\; 2s(1 + a),$$
     achieving an **exact $2\times$ improvement** as $a \to \infty$ (`1.84×` at $\sigma = \mu_f, \gamma = 10\mu_f$) and **exact equality** on 1D quadratics $f(u) = \frac{\mu_f}{2} u^2$ with $\ell$ tangent at $u^* = \frac{\sigma}{\mu_f + \sigma} y$ and $v^* = \frac{C^*}{C^* - 1} y$.

2. **Exact Weighted AM–GM Upgrade for $p$-Uniform Convexity (`Lemma bi:model`, $2\times$ at Quartics $p = 4$):**
   - In `Appendix A.2`, minimizing $2c_p t^{p-2} + 2s/t^2$ by splitting at $t = (s/c_p)^{1/p}$ discards one of the two equal terms at $p = 4$.
   - Weighted AM–GM gives the exact minimum
     $$m_S(s) \;\ge\; p\left(\frac{2}{p - 2}\right)^{1 - 2/p} c_p^{2/p}\, s^{1 - 2/p},$$
     an **exact $2\times$ upgrade for quartic regression ($p = 4$)** ($4\sqrt{c_4 s}$ vs $2\sqrt{c_4 s}$) and a **`1.89×` upgrade** for $p = 3$ and $p = 6$.

3. **Uniform $1.50\times$ / Asymptotic $2\times$ Clock-Progress Upgrade (`Lemma 4`, `lem:progress-main`) Halving the Step Horizon:**
   - Retaining the exact quadratic root $\theta_k \ge \frac{\sqrt{4Q + 1} - 1}{2Q} = \frac{1}{\sqrt{Q + 1/4} + 1/2}$ of $Q\theta^2 + \theta \ge 1$ improves `Lemma 4`'s $\theta_k > \frac{1}{2\sqrt{Q}}$ uniformly to $\theta_k > \frac{3}{4\sqrt{Q}}$ for all $Q \ge 4$ (`1.50×`), and asymptotically to $\frac{1}{\sqrt{Q}}$ as $Q \to \infty$ (**`2.00×`**), slashing `Theorems 1–2`'s step horizon from $\lceil 2\sqrt{Q}\,\tau \rceil$ to $\lceil (\sqrt{Q + 1/4} + 1/2)\tau \rceil$.

4. **$2.90\times$ Tighter Trajectory Radius $D_n$ & $2.73\times$ Smaller Local Strong-Convexity Ball $\mathcal{K}$ (`Lemma 3` & `Theorem 3(iii)`):**
   - `Appendix C.1` (line 1476) writes $T_n \le 4R^2 + S_n$ and $D_n \le 16R^2 + 2S_n$ even though Step 1 (`line 1455`) already proves $T_0 \le 2R^2$ and $D_0 \le 4R^2$, which directly implies $T_n \le 2R^2 + S_n$ and $D_n \le \max\{4R^2, 2R^2 + 2(2R^2 + S_n)\} = 6R^2 + 2S_n$.
   - Combined with the exact certified rational bound $\frac{5}{96(3 - 2\sqrt{2})} < \frac{31}{100}$ (tightening $\frac{13}{40} = 0.325$), we obtain
     $$D_n \;\le\; \frac{300}{19} R^2 \;\approx\; 15.79\,R^2 \quad (\text{vs. } \tfrac{320}{7} R^2 \approx 45.71\,R^2,\; \mathbf{2.90\times}),$$
     $$T_n \;\le\; \frac{131}{19} R^2 \;\approx\; 6.895\,R^2 \quad (\text{vs. } \tfrac{132}{7} R^2 \approx 18.86\,R^2,\; \mathbf{2.73\times}),$$
     shrinking the required local strong-convexity ball $\mathcal{K}$ in `Theorem 3(iii)` from radius $4.34\,R$ to $2.63\,R$.

5. **Exact Minimality Barrier for `Appendix B.2` Step 3–4 Constants (`c = 8` and Trigger `16`):**
   - We prove that $c(1-\theta) + \theta \le c(1 - 7\theta/8) \iff c \ge 8$ for all $\theta > 0$, certifying that $c = 8$ in $W(x^*) \le 8\eta\mathcal{Z}$ is **exact minimal** for the $7/8$ forecast decay rate, and certify $(16/15)(1 + \sqrt{8})^2 \in (15.63, 15.64) < 16$ (showing the trigger constant `16` is tight to within `2.3%`).

---

## Honest Scope & Limitations

- All algebraic upgrades, exact 1D quadratic tightness checks, AM–GM identities, clock-progress bounds, trajectory-radius closures, and minimality barriers are verified with zero floating-point arithmetic (`AST 0/0/0`) and a zero-`Classical.choice` Lean 4.36.0 kernel (`6/6` theorems, `1` axiom-free).
- All improvements apply directly to the unmodified `ELENCHUS` algorithm (`Algorithms 1–2`), sharpening its constants without changing any iterate or oracle call.

---

## Verification & Reproducibility

```bash
python -W error src/verify_elenchus_sharp.py
lean -DwarningAsError=true lean/ElenchusSharpBounds.lean
```
