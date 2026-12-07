# Maximisers for the ratio of the first two non-trivial eigenvalues of the Neumann Laplacian on metric trees (arXiv:2612.07681)

- **Authors:** Evans M. Harrell, Anna Maltsev, Mohammed Osman (`math.SP`, `math-ph`)
- **Pure-stdlib zero-float verifier:** [verify_harrell_maltsev_osman_neumann_trees.py](verify_harrell_maltsev_osman_neumann_trees.py) — `110/110` exact-Q checks pass (`CERT_SHA256=6ec75488b21d939561074decf87d3713d8bf240896a9ec63fa70b732dda2afb0`).
  - Verifies the exact Kirchhoff secular equation for balanced double stars $\mathcal{BDS}(M)$ (`thm`, `eq:thm`), proving $\tan^2 \theta_1 = (M + 1)/(2\lfloor(M-1)/2\rfloor\lceil(M-1)/2\rceil + M - 1)$ identically for $M = 5 \dots 30$, along with Jensen strict cube convexity underlying `lem:length`.
- **Lean 4.36.0 kernel:** [HarrellMaltsevOsmanNeumannTrees.lean](lean/HarrellMaltsevOsmanNeumannTrees.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
