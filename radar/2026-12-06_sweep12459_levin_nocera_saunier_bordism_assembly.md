# Sweep #12459 — Levin-Nocera-Saunier (arXiv:2506.05238): Assembly Map Model for Bordism-Invariant Functors (`arXiv:2506.05238`, Cycle #1127)

- **Date:** 2026-12-06
- **Paper:** *A model for the assembly map of bordism-invariant functors*, `arXiv:2506.05238` (`math.KT`)
- **Contribution:** [#11664 — `contributions/2026-12-06_levin_nocera_saunier_bordism_assembly/NOTE.md`](../contributions/2026-12-06_levin_nocera_saunier_bordism_assembly/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12489` | **Lemma ID:** `LEM-2026-12-06-333316486`
- **Verification:** **CLEAN PASS** — 67 zero-float sd(Delta^n) Euler & twisted metabolic Sylvester checks pass (SHA-256 `a4c6e32d16f2fb46eb054f9363f404259294d2f5ade3ae6a52310e368cb6fdf5`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified f-vectors and Euler characteristics chi(sd(Delta^n)) = 1 and chi(sd(dDelta^n)) = 1 + (-1)^(n-1) up to n = 4 alongside full chain enumerations and min/max poset projections.
Verified exact rational Sylvester congruence diagonalization for twisted metabolic bilinear forms H(r, S) = [[0, I_r], [I_r, S]], proving det = (-1)^r, total isotropy on Q^r + 0, and exact signature sig = 0.
Formalized 20 constructive Lean 4.36.0 theorems proving 1D/2D barycentric Euler invariance, twisted metabolic orthogonality and signature cancellation for arbitrary Int twists, and Poincare-Verdier split rank reduction.
