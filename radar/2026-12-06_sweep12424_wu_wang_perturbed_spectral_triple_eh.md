# Sweep #12424 — Wu-Wang (arXiv:2507.05855): Einstein-Hilbert Action for Perturbed Second-Order Spectral Triples (`arXiv:2507.05855`, Cycle #1092)

- **Date:** 2026-12-06
- **Paper:** *The Einstein-Hilbert action for perturbed second-order spectral triples*, `arXiv:2507.05855` (`math.KT`)
- **Contribution:** [#11628 — `contributions/2026-12-06_wu_wang_perturbed_spectral_triple_eh/NOTE.md`](../contributions/2026-12-06_wu_wang_perturbed_spectral_triple_eh/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12454` | **Lemma ID:** `LEM-2026-12-06-333316451`
- **Verification:** **CLEAN PASS** — 53 zero-float exact-Q/Z checks pass (SHA-256 `1ee676d7e2739811c1cbb1a7019b90466c9381177136133f82f6f17a8bea1196`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact rational Type I and Type II Wodzicki residue coefficients for dims 2m=2..20 and discovered the exact factorization 6m^3-m^4+m^2-30m+24 = -(m-1)(m-2)(m^2-3m-12).
Confirmed exact vanishing of both Laplacian and gradient perturbation terms at m=1 (2D) and m=2 (4D), recovering +-1/3 scaled scalar curvature densities.
Formalized 20 constructive Lean 4.36.0 theorems covering residue operator order -2m+2, opposite curvature signs, and exact m=1,2,3 polynomial evaluations.
