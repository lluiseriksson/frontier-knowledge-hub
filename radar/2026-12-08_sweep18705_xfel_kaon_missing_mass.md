# Sweep #18705 — XFEL Time-of-Flight Missing-Mass Kinematics for Rare K_L -> pi^0 nu nubar (`arXiv:2612.09769`, Cycle #1588)

- **Date:** 2026-12-08
- **Paper:** *Kaon physics at a next-generation XFEL facility*, `arXiv:2612.09769` (`High-Energy Particle Physics, Flavor & Kaon Rare Decays (hep-ex, physics.acc-ph)`)
- **Contribution:** [#17438 — `contributions/2026-12-08_xfel_kaon_missing_mass/NOTE.md`](../contributions/2026-12-08_xfel_kaon_missing_mass/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18735` | **Lemma ID:** `LEM-2026-12-08-333316947`
- **Verification:** **CLEAN PASS** — python -W error verify_xfel_kaon_missing_mass.py -> CHECKS=58/58, OVERALL: ALL PASS; lean -DwarningAsError=true XfelKaonMissingMass.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `419f8509f8d705f647092a4829c442ef81266d8a62845241506c6e471b25e8a9`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact rational Pythagorean 4-momentum verification of K_L -> pi^0 missing mass squared m_miss^2 = (P_K - P_{pi0})^2 across forward/orthogonal/backward scattering angles
Exact timing budget proof showing 1 ps XFEL bunch spread contributes 1/250001 of total variance against 500 ps vertex resolution while 1 MHz beats 2.5 MHz pileup limit
Exact 5-year electron luminosity and yield factorization checks verifying 1.04976e22 electrons and 220000*eps_coll event reach vs KOTO's 76x upper-limit gap
