# Sweep #5178 — Quasi-Hermitian Quantum Sensors & Precision Limits (6,300 Milestone) (`arXiv:2612.06224`, Cycle #367)

- **Date:** 2026-12-04
- **Paper:** *General theory and precision limits of quasi-Hermitian quantum sensors*, `arXiv:2612.06224` (`math-ph / quant-ph`)
- **Contribution:** [#5032 — `contributions/2026-12-04_quasi_hermitian_sensors/NOTE.md`](../contributions/2026-12-04_quasi_hermitian_sensors/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5203` | **Lemma ID:** `LEM-2026-12-04-333315727`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float exact Q(i) & 1-jet dual-number verifier OVERALL: ALL PASS (SHA-256 `aa02c38fbda4b7145ee976d9d2bb8614f16ff7baacdd20cf2ecdf9b66713660f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified H^dagger Theta = Theta H metric family across 27 nonreciprocal systems, projector admissibility Theta M_n = w_n |phi_n><phi_n|, population observable A_z forcing diag(1, q^2), and 3x3 irreducible metric ratio reconstruction.
- Verified exact 1-jet Dyson connections Gamma = Omega^{-1} dOmega, metric compatibility, physical lab response dh = Omega(dH + [Gamma, H])Omega^{-1}, and irreducible A_x(theta) calibration uniqueness (iff kappa == kappa_cal) across 18 additive/multiplicative setups.
- Verified additive spectral-width QFI saturation 4(dE)^2 = (a+b)^2/(ab), discrete Cayley SU(2) Riemann-sum Hermitian no-advantage bound Delta(G_M)^2 <= t^2 Delta(v)^2, and binary weight-derivative Fisher decomposition.
