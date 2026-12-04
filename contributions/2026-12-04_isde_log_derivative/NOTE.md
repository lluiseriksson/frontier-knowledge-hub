# Cycle #398 — arXiv:2612.04987: Logarithmic Derivatives, Conditional Densities, and Fully Labeled ISDEs

- **Paper:** *Logarithmic Derivatives, Conditional Densities, and Fully Labeled ISDEs* (Shota Osada, `arXiv:2612.04987`, `math.PR`)
- **Total Verified Theorems:** `6,920` (`6,900 -> 6,920`, +20 constructive Lean 4.36.0 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`).
- **Artifacts:**
  - Verifier: `verify_isde_log_derivative.py` (`python -W error`, zero-float `fractions.Fraction`, `OVERALL: ALL PASS`)
  - Certificate: `cert_isde_log_derivative.json` (`CERT_SHA256=d229b277c6e313d26208c654a63d7c49084ac7908a388e64bf2a4d2fe5c64212`)
  - Lean 4.36.0 Proof: `IsdeLogDerivative.lean` (20 theorems in `namespace IsdeLogDerivative`)

## Summary of Formal & Computational Verification

1. **Vandermonde Pairwise Antisymmetry & Campbell Virial Identities (`Def. Gibbs:dfn:2`, `Thm. l:ld:sine`):**
   - Verified across finite $N\in\{3,4,5\}$ rational $\beta$-ensembles that $d_i(\bm x) = \sum_{j\neq i}\frac{\beta}{x_i - x_j}$ satisfies exact total drift conservation $\sum_i d_i = 0$, virial homogeneity $\sum_i x_i d_i(\bm x) = \beta \binom{N}{2}$, and $S_N$ symmetry of $|\Delta_N(\bm x)|^2$.
2. **Conditional Density Sobolev Regularity & Sharp Critical Integrability (`Thm. Gibbs:l:4`, `Lem. lem:log-derivative-critical-exponent`, `Prop. prop:sine-airy-sharp-integrability`):**
   - Verified the algebraic $L^p$ Fisher-Sobolev chain-rule equivalence $|\mathfrak d|^p \rho = p^p |\nabla(\rho^{1/p})|^p$ linking `Assump. d_\mu^{[1]} \in L_{\mathrm{loc}}^p` to $(\mathfrak m_{R,\xi}^{[m]})^{1/p} \in W_{\mathrm{loc}}^{1,p}$.
   - Verified the discrete Hölder contradiction inequality $(\sum_{j=1}^n a_j)^q \le n^{q-1} \sum_{j=1}^n a_j^q$ at the critical collision exponent $q = 1 + \beta$, and the exact Bessel squared dimension identity $\delta = 1 + \beta$ connecting collision (`0 < \beta < 1 \iff \delta < 2`) to `L_{\mathrm{loc}}^p` integrability (`p < 1 + \beta`).
3. **Airy$_\beta$ Resolvent Counterterm & Dirichlet Polarization (`Thm. l:ld:airy`, `Thm. Gibbs:l:5`):**
   - Verified exact algebraic cancellation $2s^2/(x+s^2) - 2 = -2x/(x+s^2)$ explaining the $\frac{2\sqrt{r}}{\pi}$ Airy$_\beta$ counterterm in `eq:airy-logarithmic-derivative` with $O(r^{-1/2})$ tail bound, together with Janossy simplex scaling and carré du champ monotonicity/Cauchy-Schwarz polarization.
