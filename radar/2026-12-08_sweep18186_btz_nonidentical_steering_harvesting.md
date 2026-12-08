# Sweep #18186 — BTZ Non-Identical Directional Steering Harvesting (`arXiv:2612.08484`, Cycle #1514)

- **Date:** 2026-12-08
- **Paper:** *Can an energy gap difference optimize directional quantum steering harvesting near a BTZ black hole?*, `arXiv:2612.08484` (`Relativistic Quantum Information / BTZ Black Holes (quant-ph, gr-qc)`)
- **Contribution:** [#17014 — `contributions/2026-12-08_btz_nonidentical_steering_harvesting/NOTE.md`](../contributions/2026-12-08_btz_nonidentical_steering_harvesting/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18216` | **Lemma ID:** `LEM-2026-12-08-333316873`
- **Verification:** **CLEAN PASS** — python -W error verify_btz_nonidentical_steering_harvesting.py -> CHECKS=264/264, OVERALL: ALL PASS; lean -DwarningAsError=true BtzNonidenticalSteeringHarvesting.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `e77b579d3509971ffb38bccd2ecc8ae3374279a997e7b09eb69c2cf0af3a1649`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Q(sqrt(3)) verification of auxiliary X-state concurrence thresholds Q_a - Q_b = 3*d_2*d_3 and Q_c - Q_b = 3*d_1*d_4
Exact algebraic reduction to perturbative BTZ thresholds isolating the directional squared gap 2*Q_b = (P_B - P_A)(1 - P_A - P_B)/2
Hyperbolic redshift hierarchy gamma_B > gamma_A (T_A > T_B) and exact Gaussian asymmetry gap 4*gamma_A*gamma_B*Omega_A*Omega_B between M and C correlators
