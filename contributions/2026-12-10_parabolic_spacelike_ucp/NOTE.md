# Space-like strong unique continuation for fully nonlinear parabolic equations (`arXiv:2612.08587`)

- **Cycle:** `#3262` | **Contrib:** `#25517` | **Sweep:** `#28388`
- **Opportunity ID:** `OPP-2026-12-10-28293`
- **Domain:** `Analysis of PDEs (math.AP)`
- **Python Verifier (`-W error`):** [`verify_parabolic_spacelike_ucp.py`](./verify_parabolic_spacelike_ucp.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=4c019938377ae35a4a6cd195bb40dc06507b0aebfea0c65f41eefcbc536c69ad`
- **Lean 4.36.0 Module:** [`ParabolicSpacelikeUcp.lean`](./ParabolicSpacelikeUcp.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies nonlinear parabolic uniform ellipticity sandwich [11/6, 79/6] framing f_diff = 20/3 (eq:assumptn), geometric space-like infinite-order vanishing decay [8, 4, 2, 1, 1/2] (eq:vanishing1), and symmetric divergence matrix coercivity (eq:lp).

- Verified 3 exact-Q unique-continuation suites confirming ellipticity-Lipschitz brackets, geometric polynomial vanishing decay to k=5, and quadratic coercivity
- Formalized 20 Init-only Lean 4.36.0 theorems including ellipticity_sandwich_width, parabolic_metric_nonneg, and divergence_matrix_coercive (ALL_ZERO_BAD)
