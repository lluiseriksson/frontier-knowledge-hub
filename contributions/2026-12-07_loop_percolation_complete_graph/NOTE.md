# Cycle #1379 — Loop Percolation on the Complete Graph: 5 Killing Regimes

- **Source:** [arXiv:2612.07847](https://arxiv.org/abs/2612.07847) (`math.PR` / `math.CO`)
- **Authors:** Luca Makowiec, Artem Sapozhnikov
- **Scope:** Exact rational (`fractions.Fraction`) verification of the Symanzik / Le Jan determinant $\det(I - P_\kappa) = \kappa (n + \kappa)^{n-1}/(n - 1 + \kappa)^n$ matching exact Leibniz cycle-pack expansions on $K_3$–$K_6$, Poisson point process cumulant–Bell Gamma moments $\mathbb{E}[T_{\alpha,\beta}^m] = \prod_{i=0}^{m-1}(\alpha+i)/\beta^m$, and all $5$ $\gamma$-killing regimes, plus 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact `Fraction`): [`verify_loop_percolation_complete_graph.py`](verify_loop_percolation_complete_graph.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`LoopPercolationCompleteGraph.lean`](lean/LoopPercolationCompleteGraph.lean)
