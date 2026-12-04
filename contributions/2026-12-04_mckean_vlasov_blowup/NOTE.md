# Cycle #397 — arXiv:2612.05685: Quantitative Blow-Up and Maximal Solutions for McKean--Vlasov Diffusions

- **Paper:** *Quantitative Blow-Up and Maximal Solutions for McKean--Vlasov Diffusions* (Wei Hong, Wei Liu, Wilhelm Stannat, `arXiv:2612.05685`, `math.PR`)
- **Milestone:** **6,900 verified Lean 4.36.0 theorems** (`6,880 -> 6,900`, +20 constructive theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`).
- **Artifacts:**
  - Verifier: `verify_mckean_vlasov_blowup.py` (`python -W error`, zero-float `fractions.Fraction`, `OVERALL: ALL PASS`)
  - Certificate: `cert_mckean_vlasov_blowup.json` (`CERT_SHA256=116d7cd736c8ba26c26e118f8b489ba39dd6022c0626a9da8f3b41badb424f58`)
  - Lean 4.36.0 Proof: `McKeanVlasovBlowup.lean` (20 theorems in `namespace McKeanVlasovBlowup`)

## Summary of Formal & Computational Verification

1. **Integrated Two-Sided Lyapunov Moment Bounds (`Prop. finite-th7` / `Assump. a2`):**
   - Verified the second-moment generator identity for bilinear-kernel generalized SVGD (`Eq. int1` / `Eq. es46`):
     $$\int_{\mathbb{R}^d} \mathcal{L}_\mu |u|^2\,\mu(du) = 2\lambda_0 m + 2\lambda_1 \operatorname{Tr}(S_\mu^2) + \sigma^2 d$$
     and the sharp Frobenius Cauchy-Schwarz trace bracket $\frac{1}{d}(\operatorname{Tr} S_\mu)^2 \le \operatorname{Tr}(S_\mu^2) \le (\operatorname{Tr} S_\mu)^2$ across 24 covariance ensembles including Fig. 8.1's anisotropic Gaussian $\mu_0 = \mathcal{N}(0, \operatorname{diag}(1/2, 1/3, 1/6))$ (`m0 = 1`, `Tr(S0^2) = 7/18 in [1/3, 1]`).
2. **Table 1 (`tab:cases-1-5`) Two-Sided Blow-Up Lifetime Enclosures & Riccati Separation Audit:**
   - Using exact alternating rational Taylor/atanh enclosures (no floats), verified Cases 1–4 lifetime bounds and closed-form eigenvalue Riccati blow-up times $T^*_{\mathrm{exact}}(\sigma) = \frac{1}{\sqrt{2\lambda_1}\sigma}\arctan\!\left(\frac{\sigma}{\sqrt{2\lambda_1} s_{\max}(0)}\right)$.
   - Audited `Remark rem8.1`: for $d=1$ ($\lambda_0=0, \lambda_1>0, \sigma\neq 0$), Case 3's upper bound $T^*_{3,\mathrm{hi}} = \frac{1}{\sqrt{2\lambda_1 \sigma^2}}\arctan\!\left(\frac{\sqrt{2\lambda_1}}{\sigma m_0}\right)$ is strictly below Case 1's lower bound $\frac{1}{2\lambda_1 m_0}$ for every $(\lambda_1, \sigma, m_0) > 0$ (verified quantitatively across 6 exact rational-radical tuples), confirming **additive noise accelerates blow-up** in mean-field dynamics (even in arbitrary dimension $d\ge 1$ along the eigenbasis Riccati flow).
3. **Polynomially Weighted Lipschitz Distance $\mathcal{D}_p$ (`Prop. dis1`) & ML Applications (`Props. finite-th10, finite-th8, finite-th9`):**
   - Verified the dual test-function inequality $||x|^p - |y|^p| \le p(1+|x|^{p-1}+|y|^{p-1})|x-y|$ (`[|x|^p]_{p,\mathrm{Lip}} \le p`, `[h_R]_{p,\mathrm{Lip}} \le p`) and fourth-moment Itô differential coefficient `4(\lambda_0^+ + \lambda_1^+ R)\mathcal{M}_4 + 2(d+2)\sigma^2 R` for stochastic SVGD, alongside EKS centering and CBO translation equivariance.
