# Sweep #5661 — Subleading Fisher Spectrum in Thermal Transitions (`arXiv:2612.05072`, Cycle #407)

- **Date:** 2026-12-04
- **Paper:** *Reorganization of the Subleading Spectrum of Collective Fluctuations across Thermal Phase Transitions*, `arXiv:2612.05072` (`cond-mat.stat-mech`)
- **Contribution:** [#5497 — `contributions/2026-12-04_fisher_spectrum_ising/NOTE.md`](../contributions/2026-12-04_fisher_spectrum_ising/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5686` | **Lemma ID:** `LEM-2026-12-04-333315767`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `eeb58003f2d211a4988a0987c4de103fc6a094cfb7c18deac8bfabe822c0968b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact rational eigenvalues and weights of periodic 3x3 Ising Fisher matrix across all 512 configurations at t in {0, 1/5, 2/5, 3/5, 4/5, 9/10} with Gram-covariance trace duality.
Proved universal D4 Brillouin-zone orbit tiling identity 4 + 12(k+1) + 4k(k+1) = 4(k+2)^2 and triangular count formula for all L=2(k+2), verified against L=8,16,32,64 histograms.
Verified telescoping KL subleading entropy drop >54/100 and Marchenko-Pastur noise bound 1/sqrt(5000) < 71/5000 << r4 = 0.452 in 20 constructive Lean 4.36.0 theorems (0 Classical.choice).
