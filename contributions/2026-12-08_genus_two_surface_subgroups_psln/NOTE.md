# Genus Two Surface Subgroups in PSL(n, R) (`arXiv:2612.11594`)

- **Cycle:** `#1771` | **Contrib:** `#17942` | **Sweep:** `#19333`
- **Opportunity ID:** `OPP-2026-12-08-19363`
- **Domain:** `Geometric Topology & Lie Groups (math.GT, math.GR)`
- **Python Verifier (`-W error`):** [`verify_genus_two_surface_subgroups_psln.py`](./verify_genus_two_surface_subgroups_psln.py) — `CHECKS=23`, `OVERALL: ALL PASS`, `CERT_SHA256=18158c282d449613168a2dbcceaab49104712521e9695952c888dcf9fad21ea8`
- **Lean 4.36.0 Module:** [`lean/GenusTwoSurfaceSubgroupsPsln.lean`](./lean/GenusTwoSurfaceSubgroupsPsln.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Constructs Anosov genus-two surface subgroups in PSL(n, R) with explicit involutive conjugations M_k = A_k J of signature (k, n-k) and controlled amalgamation degrees.

- Verified exact integer matrix involutions J^2 = I, symmetry M_k^T = M_k, det(A_k) = 1, and Anosov signature counts (k, n-k)
- Formalized 20 Init-only Lean 4.36.0 theorems for signature decomposition, genus-two degree intervals, and Anosov conjugation invariants (ALL_ZERO_BAD)
