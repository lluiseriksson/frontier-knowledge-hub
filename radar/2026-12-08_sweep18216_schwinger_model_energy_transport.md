# Sweep #18216 — Schwinger Model Two-Boson Stress Correlator & Kogut-Susskind Transport (`arXiv:2612.09134`, Cycle #1544)

- **Date:** 2026-12-08
- **Paper:** *Collective energy transport in the Schwinger model from tensor networks*, `arXiv:2612.09134` (`High-Energy Physics & Quantum Computing / Lattice Gauge Theory & MPS (hep-ph, hep-th, quant-ph)`)
- **Contribution:** [#17044 — `contributions/2026-12-08_schwinger_model_energy_transport/NOTE.md`](../contributions/2026-12-08_schwinger_model_energy_transport/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18246` | **Lemma ID:** `LEM-2026-12-08-333316903`
- **Verification:** **CLEAN PASS** — python -W error verify_schwinger_model_energy_transport.py -> CHECKS=130/130, OVERALL: ALL PASS; lean -DwarningAsError=true SchwingerModelEnergyTransport.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `a4f110365cb5e10c7a1dd8a76fd17a1b028b835c744756aca671eb230244098e`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact rational variable substitution s = 4*m^2/(1 - v^2) proving 12*pi * int_{4m^2}^inf rho_m(s) ds = int_0^1 (3/2)*(1 - v^2) dv = 1 with zero floats
Exact Pythagorean mixed current-current-stress frequency splitting (p*E_q)^2 - (q*E_p)^2 = m^2*(p^2 - q^2) with exact cancellation at p=q and m=0 conformal limit
Exact 16-state N=4 Kogut-Susskind staggered spin-1/2 Gauss-law electric flux enumeration and symmetric Q=0 sector Hamiltonian verification
