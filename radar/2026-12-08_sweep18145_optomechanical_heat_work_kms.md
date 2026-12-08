# Sweep #18145 — KMS Spectral Heat-Work Separation & Sideband Cooling Refrigerator Balance (`arXiv:2612.07809`, Cycle #1473)

- **Date:** 2026-12-08
- **Paper:** *Heat and work in cavity optomechanics*, `arXiv:2612.07809` (`quant-ph`)
- **Contribution:** [#16973 — `contributions/2026-12-08_optomechanical_heat_work_kms/NOTE.md`](../contributions/2026-12-08_optomechanical_heat_work_kms/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18175` | **Lemma ID:** `LEM-2026-12-08-333316832`
- **Verification:** **CLEAN PASS** — exact Q sideband balance, Gamma_opt, backaction limit & exergy COP verifier (SHA-256 `de9c494567f1eb1edabac6959687d60e81074363df47181cb00782afc42b084b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- KMS reference splitting isolates zero-entropy coherent work dot_W = wd(J_-+J_+) and filtered thermal exergy fraction (1 - T_c/T_d).
- Exact stationary energy balance dot_W + dot_Q_{M->C}^sb = dot_Q_{C->Bc}^sb holds identically across anti-Stokes J_- and Stokes J_+ sidebands.
- Red-sideband resonance yields closed-form Gamma_opt and n_ba = n_c^b + (2n_c^b+1)*(kappa/(4*omega_m))^2 with ideal cooling COP = omega_m/omega_d.
