# Sweep #18220 — QIEA-QUBO Discovery of Garrick-Gordillo Flapping-Foil Thrust Laws (`arXiv:2612.09171`, Cycle #1548)

- **Date:** 2026-12-08
- **Paper:** *Quantum-inspired symbolic regression of flapping-foil thrust*, `arXiv:2612.09171` (`Fluid Dynamics & Scientific Machine Learning / Symbolic Regression & QUBO (physics.flu-dyn, quant-ph)`)
- **Contribution:** [#17048 — `contributions/2026-12-08_qiea_qubo_garrick_thrust/NOTE.md`](../contributions/2026-12-08_qiea_qubo_garrick_thrust/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18250` | **Lemma ID:** `LEM-2026-12-08-333316907`
- **Verification:** **CLEAN PASS** — python -W error verify_qiea_qubo_garrick_thrust.py -> CHECKS=928/928, OVERALL: ALL PASS; lean -DwarningAsError=true QieaQuboGarrickThrust.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `a8f98e4694909ceba027b360eacae09d542041b89bfe338bf317f7dee8eb0941`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Q bilinear verification of Garrick (1936) & Gordillo (2025) unsteady thin-airfoil thrust C_T^G, Theodorsen norm window 1/4 <= |C(k)|^2 <= 1, and pure heave St^2 scaling
Exact 16-state QUBO Hamiltonian decomposition for dyadic fixed-point constant recovery s(b) = sum 2^{-(r+1)} b_r recovering s = 11/16 at zero ground-state energy
Exact step-by-step discrete UVLM Kelvin circulation conservation sum Gamma_n + Gamma_s + sum Gamma_w = 0
