# Sweep #18769 — 40-Entry Elliptic Super-R-Matrix on C^{2|2} Solving CYBE, QYBE & Graded Unitarity (`arXiv:2612.10169`, Cycle #1652)

- **Date:** 2026-12-08
- **Paper:** *Elliptic solutions to the classical and quantum Yang-Baxter equations on C^{2|2}*, `arXiv:2612.10169` (`Quantum Integrable Systems, Super-Yangians & Elliptic Curve Uniformization (math-ph, nlin.SI)`)
- **Contribution:** [#17502 — `contributions/2026-12-08_elliptic_super_r_matrix_c22/NOTE.md`](../contributions/2026-12-08_elliptic_super_r_matrix_c22/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18799` | **Lemma ID:** `LEM-2026-12-08-333317011`
- **Verification:** **CLEAN PASS** — python -W error verify_elliptic_super_r_matrix_c22.py -> CHECKS=1230/1230, OVERALL: ALL PASS; lean -DwarningAsError=true EllipticSuperRMatrixC22.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `8609e850f1aec5894f5f480a78263dcc5151e4c5cdec253a8036f23d25d38fc3`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact rational Jacobi elliptic addition check on E_t (t = 2/5, eta = 1/3) over 8-dim Galois ring Q[d0, d1, d2] verifying all 4096 entries of 64x64 Z_2-graded QYBE vanish identically
Exact verification of 28-entry classical r(z) CYBE, graded skew-symmetry r_{21}(-P) = -r_{12}(P), graded unitarity R_{12}(P) R_{21}(-P) = (1 - eta^2 B(P))I, and conversion rank det = 4 eta^2 (1-t^2)
Constructive Lean 4.36.0 proofs of the Q_0/Q_1 elliptic conversion balance identity, normalized eigenvalues d1^2 + d2^2 = 2, and free-fermion t=0/t=1 degeneration counts
