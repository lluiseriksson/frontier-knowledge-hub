# Sharp Lipschitz retraction constants for hyperspaces of convex sets (`arXiv:2612.09350`)

- **Cycle:** `#2987` | **Contrib:** `#24132` | **Sweep:** `#26778`
- **Opportunity ID:** `OPP-2026-12-10-26683`
- **Domain:** `Functional Analysis & Convex Geometry (math.FA)`
- **Python Verifier (`-W error`):** [`verify_lipschitz_convex_hyper.py`](./verify_lipschitz_convex_hyper.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a7aa4be4439eb941bf0582a8323df0e73ffd7dfd6c903eb53bbfbcfd239612eb`
- **Lean 4.36.0 Module:** [`LipschitzConvexHyperspaces.lean`](./LipschitzConvexHyperspaces.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies rational Pade bounds for Hilbert sqrt(8e) < Banach 2e retraction constants thm-banach/thm-hilbert, support-function oscillation averaging eq-osc/eq-banachmean, and tree-metric + dual energy bounds eq-triangle/eq-tree.

- Verified 3 exact-Q suites covering sharp e bounds (8e < 4e^2), discrete Banach-mean support oscillation <= 2e*delta_x, and tree-metric/dual bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including hilbert_strictly_better_than_banach, banach_mean_two_point_osc, and tree_triangle_chain (ALL_ZERO_BAD)
