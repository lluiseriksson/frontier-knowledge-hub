# arXiv:2612.05630 — Bergman Kernel Estimates and Boundary Densities for Nonradial Exponential Bergman Spaces (Cycle #361)

- **Paper:** *Bergman kernel estimates and boundary densities for nonradial exponential Bergman spaces on the unit ball* (`arXiv:2612.05630`, `math.FA` / `math.CV`, Zhangjian Hu, Xiaofeng Wang, and Zhicheng Zeng)
- **Sweep / Cycle:** MSI Autonomous Knowledge-Scout Cycle #361 (`6,180 / 6,180` cumulative Lean theorems)
- **Verification Status:** **CLEAN PASS** (Pure-stdlib zero-float $\QQ(i)$ complex Hessian/projection/inverse/scaling verifier `OVERALL: ALL PASS` + 20-theorem zero-dependency constructive Lean 4.36.0 proof with `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Summary of Results Audited & Verified

1. **Complex Hessian Decomposition, Complementary Projections, & Determinant Exponent (`eq:hphi`, `eq:h-inv-phi`, `eq:hphia`, `Lemma \ref{lem:Dphi-volume}`):**
   - Verified over exact $\QQ(i)$ across dimensions $n \in \{1, 2, 3, 4\}$ and $\beta \in \{1, 2, 3\}$ (`12` exact matrix systems) that $P(z), Q(z)$ are complementary orthogonal projections, $H_{\phi_\beta}(z) = \frac{\beta}{\delta^{\beta+1}} I_n + \frac{\beta(\beta+1)}{\delta^{\beta+2}} \overline{A(z)} = \frac{\beta(1+\beta|z|^2)}{\delta^{\beta+2}}\overline{P(z)} + \frac{\beta}{\delta^{\beta+1}}\overline{Q(z)}$, and $H_{\phi_\beta}(z) H_{\phi_\beta}(z)^{-1} = I_n$.
   - Confirmed the determinant power $(\beta + 2) + (n - 1)(\beta + 1) = n(\beta + 1) + 1 = N_\beta$ matches both the Hessian determinant and the nonisotropic polycylinder volume $|D_{\phi_\beta}(z, t)| \asymp t^{2n} \delta(z)^{N_\beta}$ across `30` $(n, \beta)$ pairs.

2. **Local Boundary Comparison & Product-Weight Positivity Threshold (`Lemma \ref{lem:delta-comparison}`, `Remark \ref{rem:power-exponential-boundary}`):**
   - Verified for all $0 < \rho_0 \le 1/5$ (`20` steps) that $2\rho_0 + 2\rho_0^2 \le \frac{12}{25} < \frac{1}{2}$, ensuring $\frac{1}{2}\delta(z) < \delta(u) < \frac{3}{2}\delta(z)$ on $\overline{D_{\phi_\beta}(z, \rho_0)}$.
   - Verified the product-weight $\Psi_{\alpha,\beta,\gamma} = \frac{\gamma}{2}\phi_\beta - \frac{\alpha}{2}\log\delta$ normal and tangential relative eigenvalue corrections are both identically $\frac{\alpha}{\beta\gamma} \delta^\beta$, and that $\alpha > -\beta\gamma$ is the exact sharp positivity threshold at the origin (`18` boundary checks across `9` pairs).

3. **Kernel $L^p$ Norm Scaling & Fock Boundary Density Rescaling (`Theorem \ref{thm:intro-kernel-Lp}`, `eq:nc-volume-ratio`, `Lemma \ref{lem:model-scaled-kernel-density}`):**
   - Verified exact $L^p$ kernel scaling exponent $(-p N_\beta + N_\beta)/p = N_\beta(1/p - 1)$, global volume-ratio exponent $(-\beta/2)(-2 N_\beta/\beta) = N_\beta$, and Gaussian density rescaling $D^\pm_{\phi_\beta,\partial}(\Lambda) = c^n D^\pm_{c\phi_\beta,\partial}(\Lambda)$ across `129` checks.

## Artifacts
- Zero-float Python verifier: [`verify_nonradial_exponential_bergman.py`](verify_nonradial_exponential_bergman.py)
- Deterministic JSON certificate: [`cert_nonradial_exponential_bergman.json`](cert_nonradial_exponential_bergman.json)
- Zero-dependency constructive Lean 4.36.0 proof (20 theorems, `0 Classical.choice`, `0 sorry`, `-DwarningAsError=true`): [`NonradialExponentialBergman.lean`](NonradialExponentialBergman.lean)
