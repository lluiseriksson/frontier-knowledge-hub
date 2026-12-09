# Sweep #22159 — Tunneling spectroscopy of proximitized metal phthalocyanines from nonequilibrium Green's functions (`arXiv:2612.10886`, Cycle #2372)

- **Date:** 2026-12-09
- **Paper:** *Tunneling spectroscopy of proximitized metal phthalocyanines from nonequilibrium Green's functions*, `arXiv:2612.10886` (`Nonequilibrium Green's Functions & BdG Nambu Spectroscopy (cond-mat.mes-hall, physics.chem-ph)`)
- **Contribution:** [#20108 — `contributions/2026-12-09_nambu_bdg_trace_selfenergy/NOTE.md`](../contributions/2026-12-09_nambu_bdg_trace_selfenergy/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22189` | **Verifier SHA-256:** `8056c58a57b257029b7d3cef0ed0102f2b4cbc60ff0b0bf1087b98fda318f821`
- **Verification:** **CLEAN PASS** — `python -W error verify_nambu_bdg_trace_selfenergy.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NambuBdgTraceSelfEnergy.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q BdG Nambu zero trace, wide-band self-energy coupling sum, and Landauer-Buttiker transmission <= 1 checks
- Formalized 20 Init-only Lean 4.36.0 theorems including nambuTrace_zero, transNum_le_den, and transDen_balanced_res (ALL_ZERO_BAD)
