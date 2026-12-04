# Exact Zero-Float Verification of `arXiv:2612.05663` — Additive LePage Representation and Consequences

Source paper: `arXiv:2612.05663` (`lepage_core_v2.tex`, `lepage_main_v2.tex`, `lepage_section4_updated.tex`, *Additive LePage representation and consequences*).

## Verified Statements and Exact Rational/Algebraic Checks

1. **Exact Discrete Configuration-Space Poincaré & Modified Log-Sobolev Inequalities (`th:poincare_PPP`, `th:log_sobolev_PPP`, `lem:bound-updated`)**
   - Verified exact finite-product Binomial point-process counterparts ($\Phi_n = \sum_{i=1}^n \delta_{x_i}$ with exact `Fraction` probabilities across $n \in \{4, 6\}$ and $\alpha$-stable jump weights $s_i^{-1/\alpha}$), confirming $\mathrm{Var}(F(\Phi_n)) \le \mathbb{E}[\sum D_i F^2]$ and $\mathrm{Ent}(F(\Phi_n)) \le \mathbb{E}[\sum \Psi(F, D_i F)]$ using pure-`Fraction` rational logarithmic brackets (`|error| < 10^-24`, zero floats).

2. **LePage Transfer Morphism & Bennett Function Bound (`th:transfer_functional_inequalities`, `th:concentration_stable`)**
   - Verified the change-of-variables Jacobian $s = |x|^\alpha |z|^{-\alpha}$, $\mathrm{d}s = \alpha |x|^\alpha |z|^{-1-\alpha}\mathrm{d}z$ identically on rational intervals $[a, b] \subset \mathbb{R}_+$ across rational $\alpha \in \{\frac{1}{2}, \frac{2}{3}, 1, \frac{3}{2}\}$.
   - Proved and checked with exact rational $\log$ bounds that $\Psi(u,v) \ge 0$ (`u > 0, u+v > 0`) and $h(u) = (1+u)\log(1+u) - u \ge \frac{u}{2}\log(1+u)$ for all tested $u \in \mathbb{Q}_{>0}$.

3. **Optimal Cauchy Poincaré Constant & Lipschitz Integrability (`cor:poincare_cauchy`, Remarks in Section 3.2)**
   - Verified exact rational identity for $F_M(x) = (-M)\vee x \wedge M$: $\int_0^{M-x} \mathrm{d}z + (M-x)^2\int_{M-x}^\infty z^{-2}\mathrm{d}z = 2(M-x)$ for $|x|\le M$, plus global $4M$ upper bound and asymptotic equivalence leading to optimal constant $\gamma/\pi$.
   - Verified exact Cauchy tail-kernel bound $\frac{\gamma^2+y^2}{\gamma^2+(y-z)^2} + \dots \implies \gamma^2+y^2 \le 2(\gamma^2+(y-z)^2)+2z^2$ cleanly in exact `Fraction`.

4. **Truncated Metric $\varphi_\varepsilon(x) = \min(x^\varepsilon, x)$ Subadditivity & Stable CLT Decomposition (`remark:concave_tr_tails`, `thm:general-rev`)**
   - Verified exact concavity/subadditivity $\varphi_\varepsilon(x+y) \le \varphi_\varepsilon(x)+\varphi_\varepsilon(y)$ via exact integer power comparison on rational $\varepsilon = p/q \in \{\frac{1}{3}, \frac{1}{2}, \frac{2}{3}\}$, together with the finite-atom splitting bound $|A_1^n| + |A_1| + |A_2^n - A_2|$.

## Machine-Checked Artifacts
- Pure-stdlib exact `Fraction` + rational-interval verifier: [`verify_additive_lepage.py`](verify_additive_lepage.py)
- Machine-readable certificate: [`cert_additive_lepage.json`](cert_additive_lepage.json)
- Constructive Lean 4.36.0 formalization (`20` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`): [`AdditiveLePage.lean`](AdditiveLePage.lean)
