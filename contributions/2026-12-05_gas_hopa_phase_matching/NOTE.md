# Cycle #430 — Ultrabroadband Hollow-Core Optical Parametric Amplifier Phase Matching (`arXiv:2612.05642`)

**Authors:** Abdelrahman Almeghari, Amir Abdolvand, Federico Belli  
**Domain:** `physics.optics` (Nonlinear Fibre Optics, Four-Wave Mixing, Ultrafast UV/SWIR Sources)  
**Deliverables:**
- `verify_gas_hopa_phase_matching.py` — Pure-stdlib zero-float rational verifier (`python -W error`, `OVERALL: ALL PASS`)
- `GasHopaPhaseMatching.lean` — 20 constructive zero-dependency Lean 4.36.0 theorems (`0 sorry`, `0 Classical.choice`, `0 Quot.sound`)
- `cert_gas_hopa_phase_matching.json` — Deterministic SHA-256 certificate (`c42d2c58fd3e70977e1fd9f2f016515566fbf9aeb2fd59e93d2cf58d01a70b79`)

## Audited Results
1. **Degenerate FWM Phase-Matching Identities (`Appendix D.1`, Eqs. `eq:dbg`, `eq:dbw`, `eq:rholpm`):**
   - Verified exact cubic gas dispersion identity $(\omega_p - \Delta)^3 + (\omega_p + \Delta)^3 - 2\omega_p^3 = 6\omega_p\Delta^2$, exact waveguide dispersion identity $\frac{1}{\omega_p - \Delta} + \frac{1}{\omega_p + \Delta} - \frac{2}{\omega_p} = \frac{2\Delta^2}{\omega_p(\omega_p^2 - \Delta^2)}$, and exact linear balance $\Delta\beta_g + \Delta\beta_w = 0$.
   - Audited the approximate form in Eq. `eq:rholpm` (`u^2/3 ~ 1.928 < 2` and `(1 - \varepsilon^2)^{-1} > 1 + \varepsilon^2`).
2. **Physical Gas Pressure Windows & Nonlinear Shift (`Tables hopa_515`, `hopa_1030`):**
   - Exact rational `Fraction` evaluation of $\rho_{\mathrm{LPM}}$ yields `~6.43..8.05 bar` (Ar at `515 nm`, experimental `5.0..6.9 bar`) and `~38.6..58.1 bar` (Kr at `1030 nm`, experimental `32.0..46.0 bar`), quantitatively confirming strictly monotone pressure growth with $|\varepsilon|$ alongside the negative Kerr offset from Eq. `eq:nl` ($\Delta\beta + 2\gamma P_p = 0$) and Vincetti resonance dispersion.
3. **Anti-Resonant Cladding Gap & Cross-Pump Scaling (`Table tab:fwm-parameters`, `Table tab:peakpower`):**
   - Verified Fibre 1 (`t = 175 nm`, fused silica `n in [1.47, 1.48]`) gives first cladding resonance `lambda_res = 2t*sqrt(n^2 - 1) in [377, 382] nm`, matching the observed `375--405 nm` UV spectral gap.
   - Verified `d ~ lambda_p^2`, `L ~ lambda_p`, `P_p ~ lambda_p^4` scaling from `515 nm` to `343 nm` (`14.2 um`, `30.0 cm`, `2.70 MW`) and `257 nm` (`8.0 um`, `22.5 cm`, `0.85 MW`), plus the centered `[5/8 * lambda_p, 5/2 * lambda_p]` guidance band across all 4 pump wavelengths and `>= 0.27..0.63` UV-to-pump peak-power ratios.
