# Cycle #1380 — The Price of Capacities for Clustering Coresets

- **Source:** [arXiv:2612.07399](https://arxiv.org/abs/2612.07399) (`cs.DS`)
- **Authors:** Milind Prabhu, Chris Schwiegelshohn, Sudarshan Shyam
- **Scope:** Exact rational (`fractions.Fraction`) verification of Walsh–Hadamard Fourier analysis on $\{-1,1\}^d$ ($d=2,3,4$): Parseval identity, Proposition `prop:fourier-symmetry`, exact half-cube matrix eigenvectors $\mathsf{M} v_S = 2^{d-1}\widehat{g}(S) v_S$ (`prop:fourier-matrix`), balanced-pair coreset invariants (`lem:balanced-pairs`), and capacitated coreset crossover $k = \varepsilon^{-2}$, plus 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact `Fraction`): [`verify_capacitated_clustering_coresets.py`](verify_capacitated_clustering_coresets.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`CapacitatedClusteringCoresets.lean`](lean/CapacitatedClusteringCoresets.lean)
