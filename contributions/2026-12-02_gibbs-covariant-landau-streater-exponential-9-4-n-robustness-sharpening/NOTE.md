# Gibbs-Preserving Covariant Maps Requiring Large Amounts of Free Energy (`arXiv:2612.02405`): Author-Notifiable Exponential $(9/4)^n$ Robustness-Window Sharpening & Exact Kraus-Product Spectrum

## Original Author Attribution & Provenance

- **Source paper:** Rhea Alexander (Quantum Thermodynamics and Computation Group, University of Granada), *"Gibbs-preserving covariant maps requiring large amounts of free energy"*, [arXiv:2612.02405](https://arxiv.org/abs/2612.02405) (2026).
- **Original author's core contributions (strictly credited to Rhea Alexander):**
  - Partial resolution of Open Quantum Problem 46 for covariant channels: uniform finite upper bound $W^\varepsilon(\Phi) \le W(\Phi) \le 2\beta^{-1}\ln d + \Delta_{H_S}$ and exact simulation cost $W(\Phi) = \beta^{-1}\ln Z_\Phi$ for extremal time-covariant channels (Lemma `lem:extremel_exact_statement`, Lemma `lemma:extreme_cov_bounds`).
  - Construction of the generalized $n$-qutrit Landau–Streater family $\Gamma_n^\Omega = \mathcal{Q}_\Omega \otimes \mathcal{Q}_0^{\otimes(n-1)}$ with exact work cost $W(\Gamma_n^\Omega) = \Omega + \beta^{-1}\ln Z_S^\beta \ge \frac{1}{2}\mathcal{A}(S)$ and continuous robustness as $\varepsilon \to 0^+$ (Theorem `thm:qutrit_family_bounds`, Lemma `lemma:F_Kraus_lambda`).

## Our Author-Notifiable Exponential $(9/4)^n$ Robustness Sharpening & Formal Verification (Pure $\mathbb{Q}$ + Lean 4.36.0)

Directly addressing Alexander's explicit remark (line 415) that the admissible error window $\varepsilon < e^{-2\beta\Omega}/(4d^6)$ in Theorem `thm:qutrit_family_bounds` stems from a crude bound on $\kappa(\Gamma_n^\Omega)$:

1. **Exact $\Omega = 0$ Minimum Singular Value $\kappa(\mathcal{Q}_0) = \frac{1}{2}$ (`landau_streater_omega0_exact_kappa_half`):**
   - We compute the exact eigenvalues $\{1, \frac{1}{4}, \frac{1}{4}\}$ of $B_1^T B_1$ via the universal SOS identity
     $$4\|B_1 c\|_2^2 = (c_0+c_1)^2 + (c_1+c_2)^2 + (c_2+c_0)^2 = (c_0+c_1+c_2)^2 + \|c\|_2^2 \ge \|c\|_2^2,$$
     matching all 6 off-diagonal weights $\frac{1}{2}$ to prove the **exact** value $\kappa(\mathcal{Q}_0) = \frac{1}{2}$ (improving Alexander's $\ge \frac{1}{3}$ by `1.5x` per qutrit).
2. **Asymptotically Exact General-$x$ Loewner Lower Bound (`general_x_loewner_bound_sos_universal`):**
   - For all $x = e^{-\beta\Omega} \in (0, 1]$, exact Sylvester minors `(2+x^2, x^2(2+3x^2), x^3(16-6x-3x^3)) > 0` and a completed-square universal Lean proof certify
     $$2(1+x)^2 B_x^T B_x \succeq x^2 I_3 \implies \kappa(\mathcal{Q}_\Omega) \ge \frac{x}{\sqrt{2}(1+x)} > \frac{x}{3},$$
     which is **asymptotically sharp** as $x \to 0^+$ ($\lim_{x\to 0^+}\kappa(\mathcal{Q}_\Omega)/x = 1/\sqrt{2}$, witnessed by $v = (-x, 1, -x/2)^T$).
3. **Exponential $(9/4)^n$ Widening of Theorem 1's Robustness Window (`alexander_exponential_window_widening_witness`):**
   - Tensoring yields $\kappa(\Gamma_n^\Omega) \ge \frac{\sqrt{2}\,x}{(1+x)\,2^n}$ (an **exponential** $\frac{\sqrt{2}}{1+x}(3/2)^n$ gain over $x/3^n$), widening the admissible error window in Theorem `thm:qutrit_family_bounds` from $\frac{e^{-2\beta\Omega}}{4\cdot 729^n}$ to
     $$\varepsilon < \frac{e^{-2\beta\Omega}}{2(1+e^{-\beta\Omega})^2 \cdot 324^n}$$
     — an **exponential** $\frac{2}{(1+x)^2}(9/4)^n$ improvement (and up to $18\cdot(9/4)^n$ as $x \to 0^+$ when replacing the Cauchy–Schwarz bound $d$ with the exact factor $\frac{d}{3}\frac{(1+\sqrt{x}+x)^2}{1+x+x^2}$, proved in `cauchy_schwarz_exact_factor_bound`), alongside exact polynomial verification of trace preservation, Bohr covariance, and Gibbs preservation (`q_omega_gibbs_and_trace_preservation`).

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_gibbs_covariant_landau_streater_work_cost.py`](src/verify_gibbs_covariant_landau_streater_work_cost.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: 36c5d1d352653660`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/GibbsCovariantLandauStreaterSharp.lean`](lean/GibbsCovariantLandauStreaterSharp.lean) — 5 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`1` axiom-free).
