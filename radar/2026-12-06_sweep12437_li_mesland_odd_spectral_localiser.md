# Sweep #12437 — Li-Mesland (arXiv:2506.17143): Odd Spectral Localiser via Asymptotic Morphisms & Quasi-Projections (`arXiv:2506.17143`, Cycle #1105)

- **Date:** 2026-12-06
- **Paper:** *The odd spectral localiser via asymptotic morphisms and quasi-projections*, `arXiv:2506.17143` (`math.KT`)
- **Contribution:** [#11642 — `contributions/2026-12-06_li_mesland_odd_spectral_localiser/NOTE.md`](../contributions/2026-12-06_li_mesland_odd_spectral_localiser/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12467` | **Lemma ID:** `LEM-2026-12-06-333316464`
- **Verification:** **CLEAN PASS** — 44 zero-float exact-Q Sylvester inertia & quasi-projection checks pass (SHA-256 `60e100970c9d489e8a117d496bd684fcf5a63538a2fdd15ac2f8c286ea38ee06`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Computed exact rational Sylvester LDL^T inertia of truncated Dirac-shift localisers L_{kappa,lambda} for windings w in {-2,-1,0,1,2} over m=4,6, confirming (1/2)sig = -w.
Verified exact-Q Pythagorean functional-calculus spectral chops (2s^2-1)^2 + (2cs)^2 = 1 and matrix quasi-projection defect (2E-I)^2-I = 4(E^2-E).
Formalized 20 constructive Lean 4.36.0 theorems proving localiser block algebra, quasi-projection defect, congruence symmetry, and rank difference cancellation.
