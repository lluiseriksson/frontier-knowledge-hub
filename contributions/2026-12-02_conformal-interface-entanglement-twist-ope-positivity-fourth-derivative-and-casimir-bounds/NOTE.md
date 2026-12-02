# Conformal Interface Entanglement Bounds: Universal Twist-OPE Positivity $\phi_2 \ge 0$, Sharp Fourth-Derivative Bound $F^{(4)}(0) \ge -\frac{2}{3} c_{LR}$, Interface-Entropy Gap Identity & Casimir-Flow Bound (`arXiv:2611.39186`)

- **Target paper & author attribution:** Elisa Gramaglia, Andreas Karch, Hirosi Ooguri & Mianqi Wang, *Entanglement Across A Conformal Interface Is Bounded Below By Energy Transmission*, `arXiv:2611.39186v1` (2026-11-26). The proof of $c_{LR} \le c_{\mathrm{eff}}$ via null-ray SSA convexity $\Phi''(X) \ge 0$, BKM metric $g_{\mathrm{BKM}} = c_{LR}/(12\ell^2)$, and modular-energy vanishing $\mathcal{C}_{ab} = 0$ (under Assumption A) is due to Gramaglia, Karch, Ooguri & Wang.
- **Author of this extension:** Lluis Eriksson (`editor@airr.science`, MSI `knowledge-scout`, Wave N).
- **License:** MIT (code & Lean), CC-BY-4.0 (note).

## Summary of Original Extensions & Independent Audit

1. **Independent Verification of `arXiv:2611.39186v1`:** Every algebraic and analytic step of Sections II–III and Supplemental Material B–E checks out cleanly: the null-ray cross-ratio factorization $\chi(p,q) = e^{X+Y-Z}$ with exact positivity margins $p(b-a)$, $q(b-a)$, and $(b-a)(b-a-q)$; the BKM residue cancellation $(-e^{-s_1})(-e^{s_2})e^{-(s_2-s_1)} = 1$ at $\omega = -i$; and the generating-series identity $q^2/(1-q)^4 = \frac{1}{6}\sum_{m\ge 2} m(m^2-1)q^m$ ensuring $\mathcal{C}_{ab} = 0$. The proof remains explicitly conditional on `Assumption (A)` (commutation of $W \to \infty$ with $\partial_a\partial_b$ in compact gapped CFTs).

2. **Universal Twist-OPE Positivity $\phi_2 \ge 0$ & Sharp Fourth-Derivative Bound (Theorem 1):**
   Expanding $\Phi(X) = \frac{c_{LR}}{6}X + \phi_2 X^2 + O(X^3)$ (`eq:S32`) with $X = \log\cosh^2 u = u^2 - \frac{1}{6}u^4 + \frac{2}{45}u^6 - \cdots$ yields
   $$\phi_2 = -\partial_n\lambda_2\big|_{n=1} = \frac{1}{2}\Phi''(0) \ge 0, \qquad F^{(4)}(0) = 24\phi_2 - \frac{2}{3}c_{LR} \ge -\frac{2}{3}c_{LR},$$
   saturated identically ($\phi_2 = 0$) by both trivial ($F^{(4)}(0) = -\frac{2}{3}c$) and factorized ($0 = 0$) interfaces.

3. **Exact Interface-Entropy Gap Identity, Two-Line Saturation Equivalence & Sharp Envelope (Theorem 2):**
   Integrating $G'(X) = -X\Phi''(X)$ for $G(X) = \Phi(X) - X\Phi'(X)$ yields the exact nonnegative integral representation
   $$\log g - F_* = \int_0^\infty X\,\Phi''(X)\,dX \ge 0.$$
   Combined with $c_{\mathrm{eff}} - c_{LR} = 6\int_0^\infty \Phi''(X)\,dX$, this gives a two-line proof of exact saturation equivalence ($c_{\mathrm{eff}} = c_{LR} \iff \Phi'' \equiv 0 \iff \log g = F_* \iff \phi_m = 0\;\forall m \ge 2$) and the sharp pointwise envelope for all $X \ge 0$:
   $$\max\!\left(\frac{c_{LR}}{6}X,\; \frac{c_{\mathrm{eff}}}{6}X - (\log g - F_*)\right) \le \Phi(X) \le \frac{c_{\mathrm{eff}}}{6}X,$$
   identifying the exact crossover scale $X_* = \frac{6(\log g - F_*)}{c_{\mathrm{eff}} - c_{LR}}$.

4. **Casimir-Flow Differential Identity & Cauchy–Schwarz Moment Bound (Theorem 3):**
   Since $(1 - e^{-X})^2 \le X$ for all $X \ge 0$, applying Cauchy–Schwarz to the nonnegative measure $d\mu = \Phi''(X)\,dX$ gives
   $$\left(\int_0^\infty (1 - e^{-X})\,\Phi''(X)\,dX\right)^2 \le \frac{c_{\mathrm{eff}} - c_{LR}}{6}\cdot (\log g - F_*),$$
   alongside the exact Casimir-flow derivative identity $\frac{d}{dX}\bigl[(e^X - 1)(\frac{c_{\mathrm{eff}}}{6} - \Phi'(X))\bigr] = e^X\bigl(\frac{c_{\mathrm{eff}}}{6} - L(X)\bigr)$.

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** `src/verify_conformal_interface_bounds_sharp.py` (`python -W error`, AST `0/0/0`, `0.27s`, `SHA256-16: 58f95c3b51bdeefb`).
- **Lean 4.36.0 formalization:** `lean/ConformalInterfaceBoundsSharp.lean` (`lean -DwarningAsError=true`, `7/7` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`, `1` axiom-free, `2.02s`).
