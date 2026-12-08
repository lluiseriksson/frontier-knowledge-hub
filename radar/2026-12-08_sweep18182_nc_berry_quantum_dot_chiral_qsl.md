# Sweep #18182 — NC Berry-Curvature Quantum Dot & Chiral QSL (`arXiv:2612.08571`, Cycle #1510)

- **Date:** 2026-12-08
- **Paper:** *Non-commutativity in a Berry-curvature quantum dot: Side jumps, chiral selection, and quantum speed limits*, `arXiv:2612.08571` (`Quantum Mechanics / Mesoscopic Non-Commutative Phase Space (quant-ph, cond-mat.mes-hall)`)
- **Contribution:** [#17010 — `contributions/2026-12-08_nc_berry_quantum_dot_chiral_qsl/NOTE.md`](../contributions/2026-12-08_nc_berry_quantum_dot_chiral_qsl/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18212` | **Lemma ID:** `LEM-2026-12-08-333316869`
- **Verification:** **CLEAN PASS** — python -W error verify_nc_berry_quantum_dot_chiral_qsl.py -> CHECKS=659/659, OVERALL: ALL PASS; lean -DwarningAsError=true NcBerryQuantumDotChiralQsl.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `a97505be8e1ac972f2efb45f6f5d51bd22301f906626290537326d80b03019ef`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Generalized Bopp-shift algebraic consistency kappa^2(1-kappa^2) = theta*gamma/4 and canonical product identity mu*nu = Omega_eff^2 = 1 + (theta-gamma)^2/4
Chiral frequency determinant Omega_eff^2 - omega_L^2 = 1 - theta*gamma = omega_+*omega_-, compensation line omega_L = 0, and balanced line Omega_eff = 1
Self-calibrated dipole absorption line-strength ratio S = (2*kappa^2 - theta*eta^2)^2 / (2*kappa^2 + theta*eta^2)^2 and kick energy excess 1 + theta^2
