# Holographic Dihedral CFT Constraints: Closed-Threshold Vacuum Dominance, Hot-Phase Monotonicity, Wallis–Gautschi Separation & 3d Free Dirac Non-Sufficiency (`arXiv:2611.41674`)

- **Target paper & author attribution:** Guglielmo Grimaldi, *Constraining large $N$ CFTs from holographic entanglement*, `arXiv:2611.41674v1` (2026-11-30). The dihedral-inequality thermal bound $\beta > \beta^\star = \pi\mathrm{Vol}(\mathbb{S}^{d-1})/\mathrm{Vol}(\mathbb{S}^{d-2})$, its mutual-information application, and the 3d bound $C_T/F_0 \le 3/\pi^3$ are due to Grimaldi.
- **Author of this extension:** Lluis Eriksson (`editor@airr.science`, MSI `knowledge-scout`, Wave N).
- **License:** MIT (code & Lean), CC-BY-4.0 (note).

## Summary of Original Extensions & Audit

1. **Audit of `arXiv:2611.41674v1`:** Both main derivations (`Sections 2–3`) are mathematically sound. Minor typographical notes: Eq. `(152)` includes a redundant explicit factor $\mathrm{Vol}(\mathbb{S}^{d-2})$ inside $\int_{\mathbb{S}^{d-2}}$ (without affecting `(160)`, $\pi\Delta E_\beta$), and line `284` uses an inward-normal sign convention $f(\theta) = a'(\theta)$ whose sign cancels correctly in `(292)`.
2. **Closed-Threshold Vacuum Dominance & Universal Hot-Phase Free-Energy Monotonicity (Theorem 1):**
   Grimaldi's inequality `(194)`, $\log\hat Z(\beta) - (\beta - \beta^\star)\partial_\beta\log\hat Z(\beta) \le 0$, extends beyond $\beta > \beta^\star$:
   - **Boundary closure ($\beta = \beta^\star$):** Evaluating directly at $\beta = \beta^\star$ gives $\log\hat Z(\beta^\star) \le 0$, so vacuum dominance holds on the closed half-line $\beta \ge \beta^\star$.
   - **Hot-phase monotonicity ($0 < \beta < \beta^\star$):** Dividing by $(\beta^\star - \beta)^2 > 0$ yields
     $$\frac{d}{d\beta}\!\left(\frac{\log\hat Z(\beta)}{\beta^\star - \beta}\right) \le 0 \qquad \forall\,\beta \in (0, \beta^\star).$$
     Hence any deconfined phase obeys $\frac{\log\hat Z(\beta_2)}{\beta^\star - \beta_2} \le \frac{\log\hat Z(\beta_1)}{\beta^\star - \beta_1}$ for $0 < \beta_1 < \beta_2 < \beta^\star$.
   - **Sharp Stefan–Boltzmann ceiling:** A pure high-temperature power law $\log\hat Z(\beta) = c_{\mathrm{th}}\beta^{-(d-1)}$ obeys `(194)` if and only if $\beta \le \frac{d-1}{d}\beta^\star < \beta^\star$.
3. **Exact Product Recurrence, Wallis–Gautschi Sandwich & Uniform $\sqrt{2}$ Hawking–Page Separation (Theorem 2):**
   For every $d \ge 2$, $\beta^\star(d)\beta^\star(d+1) = \frac{2\pi^3}{d-1}$ with strict monotonicity $\beta^\star(d+1) < \beta^\star(d)$, implying the exact double-sided Wallis–Gautschi sandwich $\frac{2\pi^3}{d-1} < \beta^\star(d)^2$ (for all $d \ge 2$) and $\beta^\star(d)^2 < \frac{2\pi^3}{d-2}$ (for all $d \ge 3$), and uniform strict separation $\beta^\star(d) > \sqrt{2}\,\beta_{\mathrm{HP}}(d)$ for every $d \ge 2$ (diverging as $\sqrt{\pi d/2}$).
4. **Certified 3d Free Dirac Fermion Non-Sufficiency Witness (Theorem 3):**
   Pure-$\mathbb{Q}$ interval arithmetic (Machin $\pi$, $\operatorname{atanh}(1/3)$ $\ln 2$, Apéry $\zeta(3)$) certifies the strict 4-level hierarchy
   $$\frac{6}{\pi^4}\text{ (Einstein)} < \frac{3}{4\pi^2\ln 2 + 6\zeta(3)}\text{ (3d Free Dirac)} < \frac{3}{\pi^3}\text{ (Grimaldi)} < \frac{3}{4\pi^2\ln 2 - 6\zeta(3)}\text{ (3d Free Scalar)},$$
   proving that free 3d Dirac fermions satisfy Grimaldi's bound with $>10\%$ margin (`0.08677 < 0.09675`) despite violating MMI.
5. **Mutual-Information Threshold Monotonicity:** $x^\star(d) = \operatorname{sech}^2(\beta^\star(d)/4)$ is strictly increasing from $x^\star(2) \in (0.028, 0.029)$ to $1$ as $d \to \infty$.

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** `src/verify_holographic_dihedral_cft_sharp.py` (`python -W error`, AST `0/0/0`).
- **Lean 4.36.0 formalization:** `lean/HolographicDihedralCFTSharp.lean` (`lean -DwarningAsError=true`, `7/7` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`, `2` axiom-free).
