# Sweep #19333 — Genus Two Surface Subgroups in PSL(n, R) (`arXiv:2612.11594`, Cycle #1771)

- **Date:** 2026-12-08
- **Paper:** *Genus Two Surface Subgroups in PSL(n, R)*, `arXiv:2612.11594` (`Geometric Topology & Lie Groups (math.GT, math.GR)`)
- **Contribution:** [#17942 — `contributions/2026-12-08_genus_two_surface_subgroups_psln/NOTE.md`](../contributions/2026-12-08_genus_two_surface_subgroups_psln/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19363` | **Verifier SHA-256:** `18158c282d449613168a2dbcceaab49104712521e9695952c888dcf9fad21ea8`
- **Verification:** **CLEAN PASS** — `python -W error verify_genus_two_surface_subgroups_psln.py` -> `CHECKS=23`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GenusTwoSurfaceSubgroupsPsln.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact integer matrix involutions J^2 = I, symmetry M_k^T = M_k, det(A_k) = 1, and Anosov signature counts (k, n-k)
- Formalized 20 Init-only Lean 4.36.0 theorems for signature decomposition, genus-two degree intervals, and Anosov conjugation invariants (ALL_ZERO_BAD)
