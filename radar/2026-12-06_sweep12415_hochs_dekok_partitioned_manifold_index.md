# Sweep #12415 — Hochs-de Kok (arXiv:2507.16591): Partitioned Manifold Index for Noncompact Hypersurfaces (`arXiv:2507.16591`, Cycle #1083)

- **Date:** 2026-12-06
- **Paper:** *A partitioned manifold index theorem for noncompact hypersurfaces*, `arXiv:2507.16591` (`math.KT`)
- **Contribution:** [#11619 — `contributions/2026-12-06_hochs_dekok_partitioned_manifold_index/NOTE.md`](../contributions/2026-12-06_hochs_dekok_partitioned_manifold_index/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12445` | **Lemma ID:** `LEM-2026-12-06-333316442`
- **Verification:** **CLEAN PASS** — 133 zero-float exact-Q/Z checks pass (SHA-256 `6feef70626f1c78d5f2d8b57814b093e0e72a94e66f38d1cd8206a4bea1d9599`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact Z_2-graded product Dirac operator D = [[xi, a], [a, -xi]] squaring identically to (xi^2+a^2) I_2 via zero-float integer checks.
Verified exact odd/even Roe K-theory parity split (K_1(C*(M)) -> K_0(C*(N<=M))), tubular bi-Lipschitz cutoff bound m^2 C, and near-partition radius additivity.
Formalized 20 constructive Lean 4.36.0 theorems (0 imports, 0 sorry, 0 Classical.choice, 0 bad axioms) covering parity, Dirac cancellation, and metric bounds.
