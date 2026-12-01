# Cycle #8: Courant–Fischer Zero-Seed $W_1$-Dobrushin Sweep ($SU(2..4)$), Gauge-Covariant Local-Patch Convexity Collapsing Balaban Thresholds by $13.65\times$ ($64.4\times$ Over $\mathbb{Z}^4$), and Multi-Step Telescoping Universality + Live Non-Perturbative 4D $D_4$ Flow

- **Repository:** [`lluiseriksson/ym-d4-courant-w1-covariant-balaban-rg`](https://github.com/lluiseriksson/ym-d4-courant-w1-covariant-balaban-rg)
- **Date:** 2026-12-01
- **Verification:**
  - Lean 4.36.0 (`-DwarningAsError=true`): 5/5 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice` (`lean/YmD4CourantW1CovariantBalabanRg.lean`).
  - Zero-float exact $\mathbb{Z}/\mathbb{Q}$ Python (`python -W error`, AST `0/0/0`): 8/8 certs, `SHA256-16: d9240ae4cf3cd40e` (`src/verify_ym_d4_courant_w1_covariant_balaban_rg.py`).
  - Adversarial `pytest`: 6/6 passed (live twisted-circulant $m$-gon spectrum to $10^{-14}$, live 2-block Courant–Fischer–Schrödinger on $S^3$, live $\mathbb{Z}_2$-parity reduction, live Richardson vs $-b_0\ln 2$, Lean, exact $\mathbb{Q}$).

## Verified Breakthroughs & Honest Audits
1. **Courant–Fischer–Schrödinger + $\mathbb{Z}_2$-Parity: 100% Zero-Seed `mpmath.iv` $W_1$-Dobrushin Sweeps All 6 Models ($SU(2..4) \times$ Wilson/HK):**
   - 1-line Courant–Fischer $\lambda_1(\mu_y) \ge \frac{N^2-1}{N} - \frac{1}{2}\max \Delta_{\mathrm{HS}} H_y$ + 2-block Schur complement recovers $95.3\%$–$96.7\%$ of free Haar ($2\times$ Cycle #7), while $\mathbb{Z}_2$-parity cuts log-density oscillation $5.6\times$.
   - Beats Cycle #6 zero-seed BE on ALL 6 models, and beats **exact** Color-0 BE on both $SU(2)$ Wilson (`0.067873`, $+8.60\%$) and $SU(2)$ HK (`0.135624`, $+0.75\%$, $1.339\times$ DK), reaching `0.121905` ($1.203\times$ DK) on $SU(3)$ HK and `0.109982` ($1.086\times$ DK) on $SU(4)$ HK.
   - Exact 3-line Parseval $L^2$ proof shows higher characters cannot cancel $c_2$ in $W_1$, capping single-link $W_1$-Dobrushin at $\langle\cos\psi\rangle \lesssim 0.0745 < 1/12$.
2. **Gauge-Covariant Local-Patch Convexity Collapsing 1-Step Constructive Balaban Thresholds by $13.65\times$ ($64.4\times$ Over $\mathbb{Z}^4$):**
   - Closed-form $m$-gon twisted-circulant eigenvalues $\sin\phi\cot\frac{\phi-\pi r}{m}$, $3\times$ Zeeman sharpening, and exact On-Shell Positivity $H_{b_c}^{\mathrm{cov}} = D_{Q,b_c}^\dagger D_{Q,b_c} \succeq 0$.
   - Volume-uniform 4D Bessel-IMS certifies $\varepsilon_{\mathrm{cov}} = 0.02503$ (`D4_Qsym`, $1.82\times$ `Z4_Qstr`, $7.40\times$ `Z4_Qstaple`), collapsing $1/g_{0,\mathrm{Bal}}^2(D_4)$ from `156,019` down to **`11,429`** ($13.65\times$ collapse, $64.39\times$ faster than covariant `Z4_Qstaple`), while diagnosing the $R$-invariant IMS trade-off vs. pure local Zeeman ($\varepsilon_{\mathrm{Zeeman}} = 0.327 \implies 1/g_0^2 = 48.7$).
3. **Multi-Step Telescoping RG Universality ($125\times$ Collapse) & Live Non-Perturbative 4D $D_4$ Flow:**
   - Exact 2- and 3-step pointwise 1-loop telescoping ($10^{-13}$–$10^{-12}$); $125\times$ $\kappa$-spread collapse onto $-b_0\ln 2/N = -0.0160945$ at exact rate $b^{-2} = 1/2$ (Richardson `-0.015944` within $0.9\%$; $8.7\times$ closer to continuum than $\mathbb{Z}^4$ at $b=2$).
   - Live $L=4,6$ $SU(2)$ Monte Carlo ($\gamma\in[0.15,0.80]$) confirms unimodality, all $c_1\dots c_4 > 0$ (zero bulk phase transition), and accelerated super-perturbative 2-step Swendsen MCRG drop ($2\times$–$3.5\times$ faster than 1-loop) into the certified Color-0 $W_1$ basin.
