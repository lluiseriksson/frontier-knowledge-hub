# Sweep #18703 — Nonsymmorphic (a,c) Sublattice Valleyor Compression & XW Nodal Protection (`arXiv:2612.09762`, Cycle #1586)

- **Date:** 2026-12-08
- **Paper:** *A minimal symmetry-faithful tight-binding model of silicon valleys for spin-qubit physics*, `arXiv:2612.09762` (`Condensed Matter Physics, Semiconductor Spin Qubits & Group Theory (cond-mat.mes-hall)`)
- **Contribution:** [#17436 — `contributions/2026-12-08_silicon_valley_tight_binding/NOTE.md`](../contributions/2026-12-08_silicon_valley_tight_binding/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18733` | **Lemma ID:** `LEM-2026-12-08-333316945`
- **Verification:** **CLEAN PASS** — python -W error verify_silicon_valley_tight_binding.py -> CHECKS=16/16, OVERALL: ALL PASS; lean -DwarningAsError=true SiliconValleyTightBinding.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `3e93315b18f55e40ac43baffb2acf1819e8583e1e37f947c12df2c05319622a4`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Q[i] 2x2 unitary conjugation check proving U * (-i*tau_1) * U^H = -i*tau_3 diagonalizes silicon glide symmetry g^2 = -I in anion/cation (a,c) orbitals
Exact Brillouin zone XW topological nodal-line protection verification showing 4-bond inter-sublattice hopping H_ca vanishes identically along k_z*a = 2*pi, k_y = 0
Exact FCC shell multiplicity verification across lambda = R^2/a^2 in {0.5, 1.0, 1.5} giving (12, 6, 24) neighbors under 10x (20 -> 2) band reduction
