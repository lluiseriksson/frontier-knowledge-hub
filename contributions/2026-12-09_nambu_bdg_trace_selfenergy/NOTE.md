# Tunneling spectroscopy of proximitized metal phthalocyanines from nonequilibrium Green's functions (`arXiv:2612.10886`)

- **Cycle:** `#2372` | **Contrib:** `#20108` | **Sweep:** `#22159`
- **Opportunity ID:** `OPP-2026-12-09-22189`
- **Domain:** `Nonequilibrium Green's Functions & BdG Nambu Spectroscopy (cond-mat.mes-hall, physics.chem-ph)`
- **Python Verifier (`-W error`):** [`verify_nambu_bdg_trace_selfenergy.py`](./verify_nambu_bdg_trace_selfenergy.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=8056c58a57b257029b7d3cef0ed0102f2b4cbc60ff0b0bf1087b98fda318f821`
- **Lean 4.36.0 Module:** [`lean/NambuBdgTraceSelfEnergy.lean`](./lean/NambuBdgTraceSelfEnergy.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 4x4 BdG Nambu Hamiltonian particle-hole trace zero identity, Bogoliubov quasiparticle dispersion floor, and Landauer unitarity bound T <= 1.

- Verified 3 exact-Q BdG Nambu zero trace, wide-band self-energy coupling sum, and Landauer-Buttiker transmission <= 1 checks
- Formalized 20 Init-only Lean 4.36.0 theorems including nambuTrace_zero, transNum_le_den, and transDen_balanced_res (ALL_ZERO_BAD)
