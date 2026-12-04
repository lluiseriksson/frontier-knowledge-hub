# Sweep #5205 — Lattice Chiral Triality & Maldacena-Ludwig Boundary (`arXiv:2612.05797`, Cycle #394)

- **Date:** 2026-12-04
- **Paper:** *Lattice chiral triality and the Maldacena--Ludwig boundary condition in the fermionic Villain model*, `arXiv:2612.05797` (`hep-th`)
- **Contribution:** [#5060 — `contributions/2026-12-04_villain_chiral_triality/NOTE.md`](../contributions/2026-12-04_villain_chiral_triality/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5230` | **Lemma ID:** `LEM-2026-12-04-333315754`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float Python verifier (`OVERALL: ALL PASS`) (SHA-256 `ec11d3042beeeb5ba2c1a4b186344cedbe50b83e1d33b6d17c3418291f4bb7fe`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified H = I - 2ee^T and H' = 2uu^T - I satisfy H^2 = H'^2 = I_4, preserve zero-mode Euclidean norm, and map sector permutations v <-> c (H) and c <-> s (H') with fractional scattered charge (-1/2, 1/2, 1/2, 1/2).
- Proved Eq. eq:RootTriality symbolically in the 8-variable Pythagorean quotient ring Q[c_1,s_1,...,c_4,s_4]/(c_I^2 + s_I^2 - 1) without floats.
- Constructed explicit 16x16 Majorana Jordan-Wigner matrices confirming Gamma * tilde_Gamma = prod(i tpsi_I psi_I), Klein sign vector (-1, 1, 1, 1), and Jacobi theta_3^4 + theta_2^4 partition match through degree 40.
