# Sweep #10366 — Sharp Non-Triviality of pi_1(R_inv(Sigma_g)) for g >= 3 & 4D Product Spinors (`arXiv:2606.12283`, Cycle #814)

- **Date:** 2026-12-05
- **Paper:** *A non-trivial index difference on surfaces of genus at least 3*, `arXiv:2606.12283` (`Dirac-Invertible Metrics, KO-Index Difference & Spin Bordism`)
- **Contribution:** [#9904 — `contributions/2026-12-05_lockman_surface_index_diff/NOTE.md`](../contributions/2026-12-05_lockman_surface_index_diff/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10396` | **Lemma ID:** `LEM-2026-12-05-333316173`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_lockman_surface_index_diff.py`, `-W error`, 56 exact Hitchin-Bar-Schmutz/KO-Bott/Ahat-parity checks, sha256 `dd58dc37f4720218db564a2d5cad0b7fc7948a60ef0452a39941d46293f4f7d`) + Lean 4.36.0 (`LockmanSurfaceIndexDiff.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `dd58dc37f4720218db564a2d5cad0b7fc7948a60ef0452a39941d46293f4f7d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Sharp genus threshold g >= 3 (Theorem A): resolves pi_1(R_inv(Sigma_g)) non-triviality (surjective for g >= 5), matching the sharp harmonic spinor onset at floor((g+1)/2) >= 2.
- Failure of naive spin-bordism invariance: proves R_inv does not depend solely on spin-bordism class in dimension 2.
- 4D Bär-Dahl bridge (Theorem B): establishes non-triviality of at least one of pi_1, pi_2, pi_3(R_inv(Sigma_{g1} x Sigma_{g2})) via Omega_4^spin -> 2Z.
