# Cycle #1985 — Heat-Driven Voltage Amplification in a Superconducting Tunnel Junction (`arXiv:2612.11548`)

- **Paper:** Giacomo Trupiano, Filippo Antola, Giorgio De Simoni, Francesco Giazotto, *Heat-Driven Voltage Amplification in a Superconducting Tunnel Junction*, [`arXiv:2612.11548`](https://arxiv.org/abs/2612.11548) (`cond-mat.supr-con`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_superconducting_ndr_voltage_amp.py`](./verify_superconducting_ndr_voltage_amp.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, 0 sorry, 0 bad axioms): [`lean/SuperconductingNdrVoltageAmp.lean`](./lean/SuperconductingNdrVoltageAmp.lean)

## Verified Core Results
1. **Negative-Differential-Resistance (NDR) Voltage Gain (`eq:results-circuit-gain`, `eq:circuit-gain`):** With $r_d = -|r_d| < 0$ and load $0 < R_{L,\mathrm{eff}} < |r_d|$ ($x = R_{L,\mathrm{eff}}/|r_d| \in (0, 1)$), $g_{V,\mathrm{diff}} = r_d / (r_d + R_{L,\mathrm{eff}}) = 1/(1 - x) > 1$, with exact gain excess $g_{V,\mathrm{diff}} - 1 = x / (1 - x) > 0$.
2. **Tunnel-Junction Gap Sum/Matching Singularities (`eq:gaps`):** $\Delta_1/e = (V_\Sigma - V_m)/2$ and $\Delta_2/e = (V_\Sigma + V_m)/2$ yield $(\Delta_1 + \Delta_2)/e = V_\Sigma$ and $(\Delta_2 - \Delta_1)/e = V_m$.
3. **Load-Line & Heater Power Balance (`eq:reconstruction`, `eq:heater`):** $\delta V_T = \delta V_{\mathrm{in}} - R_{L,\mathrm{eff}}\,\delta I_T$ and $P_H = \tfrac{1}{2} I_H V_H$.
