# Sweep #30423 — Antiphase symmetry and information limits of Floquet Majorana conductance sums in quantum-dot chains (`arXiv:2612.17259`, Cycle #3517)

- **Date:** 2026-12-11
- **Paper:** *Antiphase symmetry and information limits of Floquet Majorana conductance sums in quantum-dot chains*, `arXiv:2612.17259` (`Mesoscale and Nanoscale Physics (cond-mat.mes-hall); Superconductivity (cond-mat.supr-con)`)
- **Contribution:** [#27272 — `contributions/2026-12-11_floquet_majorana_antiphase_limits/NOTE.md`](../contributions/2026-12-11_floquet_majorana_antiphase_limits/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30328` | **Verifier SHA-256:** `b99e34f21c6c77a24e026d28c2c6f8b5e6cfcf522dbe05d92ced9f2a26a46e66`
- **Verification:** **CLEAN PASS** — `python -W error verify_floquet_majorana_antiphase_limits.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FloquetMajoranaAntiphaseLimits.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Floquet-Majorana suites confirming BdG trace/determinant phase boundary, antiphase drive cancellation, and sideband L1/L2 normalization
- Formalized 20 Init-only Lean 4.36.0 theorems including bdg_block_det_diff_squares, antiphase_adjacent_cancel, and symmetric_bias_voltage_double (ALL_ZERO_BAD)
