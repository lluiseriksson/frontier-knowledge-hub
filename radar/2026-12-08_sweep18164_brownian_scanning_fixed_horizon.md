# Sweep #18164 — Fixed-Horizon Brownian Scanning (`arXiv:2612.07553`, Cycle #1492)

- **Date:** 2026-12-08
- **Paper:** *The Brownian scanning problem over a fixed horizon*, `arXiv:2612.07553` (`Stochastic Optimal Control / Bayesian Detection (math.PR, math.OC)`)
- **Contribution:** [#16992 — `contributions/2026-12-08_brownian_scanning_fixed_horizon/NOTE.md`](../contributions/2026-12-08_brownian_scanning_fixed_horizon/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18194` | **Lemma ID:** `LEM-2026-12-08-333316851`
- **Verification:** **CLEAN PASS** — python -W error verify_brownian_scanning_fixed_horizon.py -> CHECKS=134/134, OVERALL: ALL PASS; lean -DwarningAsError=true BrownianScanningFixedHorizon.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `1c05385640429f92efc169e73f160fa082d1aa00a200d6418d56e2b09d7cb23d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Radon-Nikodym dual equivalence P(T, pi) = pi_3 * V(T, phi_1, phi_2) preserving exact rank ordering
Zero-horizon limit U1 + U2 + U3 -> max{phi_1, phi_2, 1} across strict interior and uniform apex plus perturbed diagonal/elastic boundary balance
Joint optimality of Follow-the-Leader (FTL) and Follow-the-Runner-Up (FTRU) on unit sphere sum u_i^2 = 1 vs strict FTLo cap pi_1 + (pi_3*pi_2)/(2*pi_1) < 1
