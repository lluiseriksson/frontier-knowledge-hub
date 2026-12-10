# A sharp curvature threshold for degree bounds in graphs of bounded Euler genus (`arXiv:2612.08459`)

- **Cycle:** `#3303` | **Contrib:** `#25888` | **Sweep:** `#28874`
- **Opportunity ID:** `OPP-2026-12-10-28779`
- **Domain:** `Combinatorics (math.CO)`
- **Python Verifier (`-W error`):** [`verify_euler_genus_curvature_threshold.py`](./verify_euler_genus_curvature_threshold.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=be29f553b0c031eb12ae509f33ee120d03f555c97089608c55f9a75272d80cb3`
- **Lean 4.36.0 Module:** [`EulerGenusCurvatureThreshold.lean`](./EulerGenusCurvatureThreshold.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Euler genus simple & bipartite edge bounds and apex bipartite lemma e(H) <= |P| + 2|Q| + 2g (eq:eulerbounds, lem:apex), sharp curvature threshold -799/2400 with planar degree F(0, 1/800) = 12000 (thm:planar, eq:hypcurv), and variational 1-Lipschitz discrete Laplacian kappa = 2/3 (eq:variational).

- Verified 3 exact-Q topological-graph suites confirming Euler/apex edge bounds, sharp planar floor 12000, and Lin-Lu-Yau prism curvature 2/3
- Formalized 20 Init-only Lean 4.36.0 theorems including bipartite_tighter_than_simple, apex_bipartite_bound, and planar_threshold_gap_pos (ALL_ZERO_BAD)
