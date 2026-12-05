# Sweep #6047 — Tighter Additive Gaussian Noise Quantum Capacity Bounds (`arXiv:2612.04887`, Cycle #417)

- **Date:** 2026-12-04
- **Paper:** *Tighter bounds on the quantum capacity of the additive Gaussian noise channel*, `arXiv:2612.04887` (`quant-ph`)
- **Contribution:** [#5871 — `contributions/2026-12-04_gaussian_noise_quantum_capacity/NOTE.md`](../contributions/2026-12-04_gaussian_noise_quantum_capacity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-6072` | **Lemma ID:** `LEM-2026-12-04-333315777`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `fddccddf23f52f48d56e1e6d7cb962e319f226cb773a87fb302f736176bbbf34`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified canonical 4-mode symplectic preservation S_phi Omega_4 S_phi^T = Omega_4 and exact degradable threshold phi_c^2 = 27/80 at Pythagorean variance s = 3/10 (M = 5/4).
Proved exact symplectic eigenvalue gaps A_+ - A_- = 2Mu and B_+ - B_- = 4sMw universally plus strict threshold chain 1/e < 0.368 < 0.6304^2 < 159/400 < 1/2.
Formalized mod-3 root orthogonality, rank-2 mixture purity < 1, and spread lower bound s^2 >= 3/4 in 20 pure Lean 4.36.0 theorems (0 Classical.choice).
