# Sweep #19901 — Littlewood-Paley decomposition and Bergman projections on tube domains over smooth strongly convex cones (`arXiv:2612.11183`, Cycle #1894)

- **Date:** 2026-12-08
- **Paper:** *Littlewood-Paley decomposition and Bergman projections on tube domains over smooth strongly convex cones*, `arXiv:2612.11183` (`Several Complex Variables & Harmonic Analysis (math.CV)`)
- **Contribution:** [#18405 — `contributions/2026-12-08_bergman_projections_tube_domains/NOTE.md`](../contributions/2026-12-08_bergman_projections_tube_domains/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19931` | **Verifier SHA-256:** `7d4b8f44ce2b190c5f74ff5fd1daab5233629cac66725e0337192d16f42e13ac`
- **Verification:** **CLEAN PASS** — `python -W error verify_bergman_projections_tube_domains.py` -> `CHECKS=487`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BergmanProjectionsTubeDomains.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q conjugate Bergman ranges q_{nu,p}, involutive Besov duality nu'' = nu, homogeneous barrier scaling H_{t xi} = t^{-2} H_xi, and cone metric anisotropy
- Formalized 20 Init-only Lean 4.36.0 theorems for threshold 2*n^* < nu + n^*, Besov duality sign involution, and anisotropic cone metric non-negativity (ALL_ZERO_BAD)
