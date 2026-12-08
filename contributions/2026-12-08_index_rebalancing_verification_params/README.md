# Cycle #2110 — Index Rebalancing Equilibrium Coefficients & Verification Roots (`arXiv:2612.11507`)

- **Paper:** Khizar Qureshi, Jose Blanchet, *Forecasting Index Rebalancing with Private Inventories*, [`arXiv:2612.11507`](https://arxiv.org/abs/2612.11507) (`q-fin.MF`, `math.OC`, `q-fin.TR`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_index_rebalancing_verification_params.py`](./verify_index_rebalancing_verification_params.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/IndexRebalancingVerificationParams.lean`](./lean/IndexRebalancingVerificationParams.lean)

## Verified Core Results
1. **Symmetric Cost Verification Condition (`prop:region-verification`):** Exact rational checks on linear coefficient identities $b = 1 - \rho$, $c = \lambda b$, separation relation $a_i^* = c_i + s(\theta_i - m_i)$, and $M_+ - M_- = \lambda + 2(Q_s + R_s)$.
2. **Critical Quadratic Minimal Polynomials (`thm:region-classification`):** Exact rational verification that critical values $\rho_0 = (3 - \sqrt{7})/2$ and $\rho_c = 2 - \sqrt{2}$ satisfy exact integer quadratics $2\rho_0^2 - 6\rho_0 + 1 = 0$ and $\rho_c^2 - 4\rho_c + 2 = 0$, while verified $(s, \rho)$ solve $\Psi(s, \rho) = sH_s + A_s = 0$ with $H_s \ge 0$.
