# Sweep #18715 — De Sitter Core Curvature Ratios, Even-z Quadrupole Halving & Multiband (1,6,0) Orbits (`arXiv:2612.09749`, Cycle #1598)

- **Date:** 2026-12-08
- **Paper:** *Periodic orbit waveforms and axial ringdown of a nonsingular hairy Bardeen black hole*, `arXiv:2612.09749` (`General Relativity, Regular Black Holes & Gravitational Waveforms (gr-qc)`)
- **Contribution:** [#17448 — `contributions/2026-12-08_hairy_bardeen_periodic_orbits/NOTE.md`](../contributions/2026-12-08_hairy_bardeen_periodic_orbits/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18745` | **Lemma ID:** `LEM-2026-12-08-333316957`
- **Verification:** **CLEAN PASS** — python -W error verify_hairy_bardeen_periodic_orbits.py -> CHECKS=148/148, OVERALL: ALL PASS; lean -DwarningAsError=true HairyBardeenPeriodicOrbits.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `cdd8f28b4659ebbf58f0fd9d735b322a831da0d28b50c4d4eacbf884851f5436`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact ADM scaling M/M_ADM = 1 - s and exact screened charge combination (1-s)*g^2 = M*Q^2/M_ADM^3 plus exact de Sitter core ratios 6*K = R^2 and 3*K = 2*RicSq
Exact Levin-Perez-Giz coprimality gcd(z*(1+w)+v, z) = 1 and quadrupole repetition period T_h = z/gcd(z,2) * T_r (exact halving for even leaves z=2,4,6)
Exact EHT Sgr A* VLTI [-0.17, 0.01] & Keck [-0.14, 0.05] consistency for multiband benchmark (0.45, 0.25, 29) at delta = -0.138178 and photon bound W(3) >= 1/27
