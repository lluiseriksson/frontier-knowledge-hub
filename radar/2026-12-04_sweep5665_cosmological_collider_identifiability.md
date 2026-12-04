# Sweep #5665 — Cosmological Collider Tree Protection & Loop Lifting (`arXiv:2612.05979`, Cycle #411)

- **Date:** 2026-12-04
- **Paper:** *Coupling identifiability in cosmological collider physics: Tree protection and loop lifting*, `arXiv:2612.05979` (`hep-th`)
- **Contribution:** [#5501 — `contributions/2026-12-04_cosmological_collider_identifiability/NOTE.md`](../contributions/2026-12-04_cosmological_collider_identifiability/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5690` | **Lemma ID:** `LEM-2026-12-04-333315771`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `4452c7d3f8bc400b365ade0da744924b8c913b9d7fc0a99bc428b4d553206a09`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified trapezoidal Vandermonde cancellation vanishes identically for degrees <=2, matches -(delta^3/12)F'''(m) through degree 4, and verified exact baseline det L = eps.
Proved algebraic bright/dark orthogonality, dark cubic vanishing q12 = bt/(1+t), and formal power-series Schur protection X K_eff = O(delta^3) zero through quadratic order.
Verified loop-lifting ratio invariance (D_u(q_ii/a_i)=0), contact shapes C_t/C_s, and exact Q[i] descendants b(3i/2), d(3i/2) in 20 pure Lean 4.36.0 theorems (0 Classical.choice).
