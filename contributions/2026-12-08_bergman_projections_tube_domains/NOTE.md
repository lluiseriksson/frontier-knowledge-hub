# Littlewood-Paley decomposition and Bergman projections on tube domains over smooth strongly convex cones (`arXiv:2612.11183`)

- **Cycle:** `#1894` | **Contrib:** `#18405` | **Sweep:** `#19901`
- **Opportunity ID:** `OPP-2026-12-08-19931`
- **Domain:** `Several Complex Variables & Harmonic Analysis (math.CV)`
- **Python Verifier (`-W error`):** [`verify_bergman_projections_tube_domains.py`](./verify_bergman_projections_tube_domains.py) — `CHECKS=487`, `OVERALL: ALL PASS`, `CERT_SHA256=7d4b8f44ce2b190c5f74ff5fd1daab5233629cac66725e0337192d16f42e13ac`
- **Lean 4.36.0 Module:** [`lean/BergmanProjectionsTubeDomains.lean`](./lean/BergmanProjectionsTubeDomains.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Determines the sharp mixed-norm Bergman projection range q'_{nu,p} < q < q_{nu,p} with q_{nu,p} = min(p,p')(1 + nu/n^*), Besov duality, and cone Legendre Hessian scaling.

- Verified exact Q conjugate Bergman ranges q_{nu,p}, involutive Besov duality nu'' = nu, homogeneous barrier scaling H_{t xi} = t^{-2} H_xi, and cone metric anisotropy
- Formalized 20 Init-only Lean 4.36.0 theorems for threshold 2*n^* < nu + n^*, Besov duality sign involution, and anisotropic cone metric non-negativity (ALL_ZERO_BAD)
