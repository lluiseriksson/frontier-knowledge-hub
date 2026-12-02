# On Mode Stability via Seiberg–Witten Theory (5D Myers–Perry–dS & Rotating Topological Stars): Lemma A.3 Cubic Positivity Closure, 19 Exact Rational-Horizon Black Holes, and First Exact Rational Analytic Bound State

## Original Author Attribution & Provenance

- **Source paper:** Michele Giorgi (University of Geneva) & Alba Grassi (University of Geneva & CERN), *"On Mode Stability via Seiberg-Witten Theory"*, [arXiv:2612.02455](https://arxiv.org/abs/2612.02455) (CERN-TH-2026-295, 2026).
- **Original authors' core contributions (strictly credited to Giorgi & Grassi):**
  - Application of Nekrasov–Shatashvili / Seiberg–Witten (SW) mass-permutation isospectralities to scalar perturbations of five-dimensional Myers–Perry–de Sitter (MP–dS) black holes (Theorems 2.4 & 2.5, Corollaries 2.5 & 2.6, enlarging the proven mode-stability region for $\mathrm{Im}(\omega) \ge 0$), asymptotically flat MP black holes (proving RCHE $\leftrightarrow$ DCHE isospectrality and full massless scalar stability for $\mathrm{Im}(\omega)\ge 0$), and rotating topological stars (RTS; Theorems 4.3–4.5 and the explicit analytic bound-state family of Proposition 4.6).

## Our Formally Verified Algebraic Core & Proof Closures (Pure $\mathbb{Q}$ + Lean 4.36.0)

1. **Formal Gap Closure of Lemma A.3 Cubic Positivity ($c_0, c_1, c_2, c_3 > 0$, lines 3133–3139):**
   - Giorgi & Grassi factor $\tilde A_0(z)\tilde\Omega^2 - B(z)^2\Gamma^2 = (t-z)\sum_{n=0}^3 c_n(z-1)^n$ and state *"we can show that all these coefficients are strictly positive"* without expanding the nontrivial steps for $c_1$ and $c_2$.
   - We supply and formally prove in Lean 4.36.0 the complete algebraic proofs for all four coefficients:
     - **`lemma_a3_c0_and_c3_strict_positivity`:** direct positive regrouping using Lemma A.1 ($\gamma_1^2\Omega_1 \ge \gamma_0^2\Omega_0, \gamma_2^2\Omega_2$).
     - **`lemma_a3_c1_strict_positivity_via_cancellation`:** 1-line cancellation from Lemma A.2 ($\tilde\Omega^2 \ge \Gamma^2\Omega_1\Omega_2$):
       $$(\gamma_1 - \gamma_0)\tilde\Omega^2 + \Gamma^2(\gamma_0\Omega_0 - \gamma_1\Omega_1)\Omega_2 \ge \Gamma^2\Omega_2\gamma_0(\Omega_0 - \Omega_1) > 0.$$
     - **`lemma_a3_c2_strict_positivity_two_case_closure`:** complete 2-case proof splitting on $\Gamma \ge 2\gamma_2$ (exact identity $(\Gamma-2\gamma_2)\tilde\Omega(\Gamma\Omega_0-\tilde\Omega) + 2\gamma_2\Gamma\Omega_0(\tilde\Omega-\Gamma\Omega_2) > 0$) vs $\Gamma < 2\gamma_2$ (where $\gamma_2 > \gamma_1$ and $\gamma_1^2\Omega_1 \ge \gamma_2^2\Omega_2$ force $\gamma_1\Omega_1 > \gamma_2\Omega_2$ and hence $\tilde\Omega - 2\gamma_2\Omega_2 > 0$).
2. **Exact Catalog of 19 Rational-Horizon 5D MP–dS Black Holes & Full Appendix A Audit:**
   - Constructed all `19` exact rational-horizon 5D MP–dS solutions (with rational $\sqrt{\rho_i}, a, b, M, \gamma_i, \Omega_i^{(\alpha)}$; e.g. $(r_0,r_1,r_2,a,b) = (\frac{2}{15},\frac{9}{15},\frac{10}{15},\frac{6}{15},\frac{2}{15})$) and certified zero-error equality across Lemma 2.1 ($\mathcal{D}_\Delta = \prod_{i<j}(\rho_j-\rho_i)^2$), Lemma A.1 (eqs. 3029–3030), Lemma A.2, Lemma A.3, Lemma A.5 (eq. 3201), Lemma A.6 (eqs. 3237 & 3242), and Corollary 2.5 (eq. 1236, also proved universally in `equal_momenta_vieta_and_rts_radial_positivity`).
3. **Exact Rational Rotating Topological Star & First Exact Rational Analytic Bound State (Proposition 4.6):**
   - Constructed the exact rational RTS geometry $(r_b, r_s, a) = (25, 9, 6)$ ($a_b = 15/2, a_s = 9/2, r_+ = 27, r_- = 7$), proved eq. (2661) universally in Lean (`equal_momenta_vieta_and_rts_radial_positivity`), verified eqs. (2274) and (2647), and discovered the **exact rational analytic bound state** $(m, p, \omega, \kappa, \mu^2) = (18, 0, 2, 1, 5)$ with $\alpha = \gamma = 27/4$ and exact integer separation constant $\lambda = 313$ — verifying identically zero degree-4 radial ODE residual for $R(r) = (r - 7)^{-27/4}(r - 27)^{27/4}e^{-r}$!

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_seiberg_witten_mode_stability_sharp.py`](src/verify_seiberg_witten_mode_stability_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: 9bfcd4f9789aa445`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/SeibergWittenModeStabilitySharp.lean`](lean/SeibergWittenModeStabilitySharp.lean) — 5 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`1` axiom-free).
