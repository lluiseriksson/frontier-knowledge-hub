# Sullivan's multi-bubble isoperimetric conjecture and its spherical analogue (`arXiv:2612.10723`)

- **Cycle:** `#2458` | **Contrib:** `#20963` | **Sweep:** `#23134`
- **Opportunity ID:** `OPP-2026-12-09-22660`
- **Domain:** `Differential Geometry & Spherical Multi-Bubble Clusters (math.DG, math.MG)`
- **Python Verifier (`-W error`):** [`verify_spherical_multibubble_cluster.py`](./verify_spherical_multibubble_cluster.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9e6e7c7b1ae65deaf1fa72cc460381f906c6142dafb66832c45989302ab37c05`
- **Lean 4.36.0 Module:** [`lean/SphericalMultibubbleCluster.lean`](./lean/SphericalMultibubbleCluster.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies interface perimeter double-counting P_X = 1/2 sum Per_X(Omega_i), spherical volume partition conservation, and triple-junction equilibrium.

- Verified 3 exact-Q interface perimeter double-counting, cluster rank 2 <= q <= n + 2 feasibility, and planar force-balance C(-xi) + beta = 0 checks
- Formalized 20 Init-only Lean 4.36.0 theorems including perimeter_double_three, bubble_count_min, and multibubble_isop_chain (ALL_ZERO_BAD)
