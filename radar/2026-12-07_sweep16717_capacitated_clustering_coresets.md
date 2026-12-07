# Sweep #16717 — The Price of Capacities for Clustering Coresets (`arXiv:2612.07399`, Cycle #1380)

- **Date:** 2026-12-07
- **Paper:** *The Price of Capacities for Clustering Coresets*, `arXiv:2612.07399` (`cs.DS`)
- **Contribution:** [#15640 — `contributions/2026-12-07_capacitated_clustering_coresets/NOTE.md`](../contributions/2026-12-07_capacitated_clustering_coresets/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16747` | **Lemma ID:** `LEM-2026-12-07-333316739`
- **Verification:** **CLEAN PASS** — 100/100 exact Walsh-Hadamard Fourier, half-cube eigenvector & capacitated crossover checks pass (SHA-256 `7f2f66304d618224c0675e50e3215d8d04e67572d9f8319af50b5ce6961afcdc`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified exact rational Walsh-Hadamard Parseval identities and Proposition prop:fourier-symmetry across the hypercube {-1,1}^d for d=2,3,4.
- Verified exact half-cube matrix eigenvectors M v_S = 2^(d-1) g_hat(S) v_S (prop:fourier-matrix) and balanced-pair coreset invariants (lem:balanced-pairs).
- Verified exact capacitated clustering coreset crossover k = eps^(-2) comparing k*eps^(-4) against k^2*eps^(-2), plus 20 zero-axiom constructive Lean 4.36.0 theorems.
