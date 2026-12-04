# Cycle #367 (6,300 Milestone): General Theory and Precision Limits of Quasi-Hermitian Quantum Sensors (`arXiv:2612.06224`)

- **arXiv ID:** `2612.06224` (`math-ph`, `quant-ph`)
- **Contribution ID:** `contributions/2026-12-04_quasi_hermitian_sensors`
- **Target Theorem Milestone:** **`6,300 / 6,300`** cumulative machine-checked Lean 4.36.0 theorems

## Summary of Audited Claims & Exact Verifications

1. **Metric Ambiguity & Operational Removal (`general_metric`, `observable_quasi_hermiticity`, `relative_metric_weights`, `arkhipov_metric`):**
   - Verified over exact $\mathbb{Q}(i)$ across `9` parameter points $(E, q)$ and arbitrary positive weights $(w_+, w_-)$ (`27` matrix systems): biorthogonality $\langle \phi_m | \psi_n \rangle = \delta_{mn}$, completeness, $H^\dagger \Theta = \Theta H$, Sylvester positivity $\det\Theta = q^2 w_+ w_- / 4 > 0$, $\langle \psi_m | \Theta | \psi_n \rangle = w_n \delta_{mn}$, and energy projector admissibility $\Theta M_\pm = M_\pm^\dagger \Theta = w_\pm |\phi_\pm\rangle\langle\phi_\pm|$.
   - Confirmed population observable $A_z = \mathrm{diag}(1,-1)$ uniquely forces $w_+/w_- = 1$ ($\Theta = \mathrm{diag}(1, q^2)$), plus a `3x3` irreducible calibration verification recovering $(w_1/w_0, w_2/w_0) = (3, 6)$ cleanly.

2. **Dyson-Map / Connection Ambiguity & Fixed-Observable Calibration (`metric_connection`, `nonreciprocal_connection_family`, `connection_calibration`, `nonreciprocal_transverse_calibration`):**
   - Implemented exact 1-jet dual numbers over $\mathbb{Q}(i)$ for both the additive ($\delta=\tfrac{1}{2}, \theta_0 = -\tfrac{7}{16}$) and multiplicative ($\delta=2, \theta_0=3$) nonreciprocal models across $\kappa, \kappa_{\mathrm{cal}} \in \{0, 2, -\tfrac{3}{2}\}$ (`18` calibration systems).
   - Verified $\Omega_\kappa^\dagger \Omega_\kappa = \Theta$, metric compatibility $\partial_\theta \Theta = \Gamma_\theta^\dagger \Theta + \Theta \Gamma_\theta$, $\partial_\theta h_\kappa|_{\theta_0} = (\partial_\theta E)\sigma_x + \kappa E \sigma_y$, and that $\partial_\theta A_x + [\Gamma_\theta^{(\kappa)}, A_x] = 0$ holds **if and only if** $\kappa = \kappa_{\mathrm{cal}}$.

3. **Additive Signal Strength & Hermitian Reference No-Advantage Bound (`app_quasi_hermitian_signal`, `additive_sensor_qfi`, `general_matched_signal_comparison`):**
   - Verified exact physical signal operator $\partial_\theta H_{\mathrm{add}} + [\Gamma_\theta^{(0)}, H_{\mathrm{add}}] = \frac{a+b}{2}\begin{pmatrix} 0 & b^{-1} \\ a^{-1} & 0 \end{pmatrix}$ and $\Delta(\partial_\theta h_0)^2 = \frac{(\delta^2+2\theta\delta+1)^2}{\delta(\delta+\theta)(1+\delta\theta)} = 4(\partial_\theta E)^2$.
   - Verified `Delta(G_M)^2 <= t^2 Delta(v)^2` over `4` exact Cayley-$SU(2)$ unitary steps (`4` parameter sets) and checked `metric_fisher_decomposition` when $\partial_\theta \Pi_n \ne 0$.

## Artifacts & Checks
- Python verifier: [verify_quasi_hermitian_sensors.py](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-04_quasi_hermitian_sensors/verify_quasi_hermitian_sensors.py) (`python -W error`, pure stdlib exact $\mathbb{Q}(i)$ 1-jets, zero floats)
- JSON certificate: [cert_quasi_hermitian_sensors.json](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-04_quasi_hermitian_sensors/cert_quasi_hermitian_sensors.json)
- Lean 4.36.0 proof: [QuasiHermitianSensors.lean](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-04_quasi_hermitian_sensors/QuasiHermitianSensors.lean) (`20` theorems, `lean -DwarningAsError=true`, zero `sorry`, zero warnings, zero `Classical.choice`)
