# Sweep #19992 — Heat-Driven Voltage Amplification in a Superconducting Tunnel Junction (`arXiv:2612.11548`, Cycle #1985)

- **Date:** 2026-12-08
- **Paper:** *Heat-Driven Voltage Amplification in a Superconducting Tunnel Junction*, `arXiv:2612.11548` (`Superconductivity & Quantum Electronics (cond-mat.supr-con)`)
- **Contribution:** [#18496 — `contributions/2026-12-08_superconducting_ndr_voltage_amp/NOTE.md`](../contributions/2026-12-08_superconducting_ndr_voltage_amp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20022` | **Verifier SHA-256:** `27385cbd3c2b56a5471bd92ac916c8124d9bc8b0680405cd0a622a7474236503`
- **Verification:** **CLEAN PASS** — `python -W error verify_superconducting_ndr_voltage_amp.py` -> `CHECKS=37`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SuperconductingNdrVoltageAmp.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 37 exact-Q NDR circuit gains, gap reconstruction Delta_{1,2}/e = (V_Sigma -/+ V_m)/2, load lines, and heater half-power balances
- Formalized 20 Init-only Lean 4.36.0 theorems including stabilityMargin_pos, gap_sum_reconstruct, and ndr_gain_amplifies_step (ALL_ZERO_BAD)
