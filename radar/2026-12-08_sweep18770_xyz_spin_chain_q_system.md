# Sweep #18770 — Elliptic Minimal Q-System & 3M Bilinear TQ Basis Capturing Full 2^L XYZ Spectrum (`arXiv:2612.10846`, Cycle #1653)

- **Date:** 2026-12-08
- **Paper:** *Complete spectrum of the XYZ spin chain from a Q-system*, `arXiv:2612.10846` (`Quantum Spin Chains, Bethe Ansatz Completeness & Elliptic Theta Identities (math-ph, hep-th)`)
- **Contribution:** [#17503 — `contributions/2026-12-08_xyz_spin_chain_q_system/NOTE.md`](../contributions/2026-12-08_xyz_spin_chain_q_system/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18800` | **Lemma ID:** `LEM-2026-12-08-333317012`
- **Verification:** **CLEAN PASS** — python -W error verify_xyz_spin_chain_q_system.py -> CHECKS=4026/4026, OVERALL: ALL PASS; lean -DwarningAsError=true XyzSpinChainQSystem.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `5aeb306588cc735ecacd22d25c6d0d510024e60a11efe2df13c1d231a7fd2bd7`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exhaustive formal Laurent and integer-lattice check of the 3n-theta3 product bijection (m, l) <-> (r, j, k) decoupling 2m^2 + l^2 into 6j^2 + 3k^2 + r^2 - 4jr + 2rk with zero j*k cross term
Exact polynomial ring Q[u] verification of Wronskian Baxter TQ relation and Hirota spin-1 fusion identity T_0 T_1 = T_{1/2}^+ T_{1/2}^- - T_0^{[2]} T_0^{[-2]}
Verification of bilinear TQ rank 6M^2 selection rule and Table 1 exact sector recovery 2^L for L = 6, 8, 10, 12 filtering out 0, 1, 7, 14 singular unphysical roots
