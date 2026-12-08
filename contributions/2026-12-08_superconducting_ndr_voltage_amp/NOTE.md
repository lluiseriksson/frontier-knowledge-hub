# Heat-Driven Voltage Amplification in a Superconducting Tunnel Junction (`arXiv:2612.11548`)

- **Cycle:** `#1985` | **Contrib:** `#18496` | **Sweep:** `#19992`
- **Opportunity ID:** `OPP-2026-12-08-20022`
- **Domain:** `Superconductivity & Quantum Electronics (cond-mat.supr-con)`
- **Python Verifier (`-W error`):** [`verify_superconducting_ndr_voltage_amp.py`](./verify_superconducting_ndr_voltage_amp.py) — `CHECKS=37`, `OVERALL: ALL PASS`, `CERT_SHA256=27385cbd3c2b56a5471bd92ac916c8124d9bc8b0680405cd0a622a7474236503`
- **Lean 4.36.0 Module:** [`lean/SuperconductingNdrVoltageAmp.lean`](./lean/SuperconductingNdrVoltageAmp.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves NDR differential voltage gain g_V = r_d/(r_d + R_L) = 1/(1-x) > 1, BCS gap sum/matching singularities, and load-line linearity.

- Verified 37 exact-Q NDR circuit gains, gap reconstruction Delta_{1,2}/e = (V_Sigma -/+ V_m)/2, load lines, and heater half-power balances
- Formalized 20 Init-only Lean 4.36.0 theorems including stabilityMargin_pos, gap_sum_reconstruct, and ndr_gain_amplifies_step (ALL_ZERO_BAD)
