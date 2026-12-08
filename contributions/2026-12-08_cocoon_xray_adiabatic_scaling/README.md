# Cycle #2109 — Neutron-Star Merger Cocoon Adiabatic X-Ray Scaling Laws (`arXiv:2612.11510`)

- **Paper:** Cui-Yuan Dai et al., *A fast X-ray transient consistent with the cocoon emission from a neutron star merger*, [`arXiv:2612.11510`](https://arxiv.org/abs/2612.11510) (`astro-ph.HE`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_cocoon_xray_adiabatic_scaling.py`](./verify_cocoon_xray_adiabatic_scaling.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/CocoonXrayAdiabaticScaling.lean`](./lean/CocoonXrayAdiabaticScaling.lean)

## Verified Core Results
1. **Exact Cleared-Exponent Power-Law Scaling Identities (`main.tex`):** Exact integer/rational verification of adiabatic cooling ratio $(E^c_{\text{th,iso}} / (\Gamma_c E'^c_{\text{th}}))^3 = V'_c(R_{\text{bo}})/V'_c(R_{\text{diff}})$, peak luminosity cube $L_p^3 t_{\text{diff}}^3 = (E^c_{\text{th,iso}})^3$, and 12th-power effective temperature identity $(T_{\text{eff}})^4 R_{\text{diff}}^2 \propto \Gamma_c^2 L_p$ without floating-point roots!
2. **Structured Jet Off-Axis Angular Ordering (`main.tex`):** Exact rational checks on isotropic kinetic energy Gaussian exponent $E_k(\theta_1) \ge E_k(\theta_2)$ equivalence to $\theta_1^2 \le \theta_2^2$.
