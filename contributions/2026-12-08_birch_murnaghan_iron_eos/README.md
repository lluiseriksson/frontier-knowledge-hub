# Cycle #1991 — Third-Order Birch–Murnaghan Iron EOS & Gutzwiller Double-Counting (`arXiv:2612.11562`)

- **Paper:** Ina Park, Junjie Jiang, Yang Sun, Samuele Giuli, Jae-Mo Lihm, Olivier Gingras, Renata M. Wentzcovitch, *Capturing many-body electronic correlations in the equations of state of iron at Earth's mantle conditions*, [`arXiv:2612.11562`](https://arxiv.org/abs/2612.11562) (`cond-mat.mtrl-sci`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_birch_murnaghan_iron_eos.py`](./verify_birch_murnaghan_iron_eos.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, 0 sorry, 0 bad axioms): [`lean/BirchMurnaghanIronEos.lean`](./lean/BirchMurnaghanIronEos.lean)

## Verified Core Results
1. **Exact Birch–Murnaghan Finite-Strain Derivative & Gibbs Legendre Dual (`eq:BM3`, `eq:P_BM3`):** For $x = \eta^2 = (V_0/V)^{2/3} \ge 1$ and strain $f = \frac{1}{2}(x-1) \ge 0$, exact differentiation proves $P(V) = -(\partial F / \partial V)_T = \frac{3 B_0}{2}(\eta^7 - \eta^5)\bigl[1 + \frac{3}{4}(B_0' - 4)(\eta^2 - 1)\bigr]$, yielding $P(V_0)=0$, positive compression $P(V)>0$ for $V < V_0$ ($\eta > 1$), and equilibrium isothermal bulk modulus $B_T(V_0) = -V_0 P'(V_0) = B_0$.
2. **DFT+gGA Double-Counting Exact Potential (`Sigma_DC`, `E_DC`, `eq:F_total`):** For $\Sigma_{\mathrm{DC}} = \bar{U}(n_d^0 - \tfrac{1}{2})$ and $E_{\mathrm{DC}}(n_d) = \frac{\bar{U}}{2}n_d^0(n_d^0 - 1) + \Sigma_{\mathrm{DC}}(n_d - n_d^0)$, exact linear differentiation gives $\partial E_{\mathrm{DC}}/\partial n_d = \Sigma_{\mathrm{DC}}$ and spinless $n_d^0 = 1/2 \implies \Sigma_{\mathrm{DC}} = 0$.
