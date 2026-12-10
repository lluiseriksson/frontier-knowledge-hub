# Sweep #28874 — A sharp curvature threshold for degree bounds in graphs of bounded Euler genus (`arXiv:2612.08459`, Cycle #3303)

- **Date:** 2026-12-10
- **Paper:** *A sharp curvature threshold for degree bounds in graphs of bounded Euler genus*, `arXiv:2612.08459` (`Combinatorics (math.CO)`)
- **Contribution:** [#25888 — `contributions/2026-12-10_euler_genus_curvature_threshold/NOTE.md`](../contributions/2026-12-10_euler_genus_curvature_threshold/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28779` | **Verifier SHA-256:** `be29f553b0c031eb12ae509f33ee120d03f555c97089608c55f9a75272d80cb3`
- **Verification:** **CLEAN PASS** — `python -W error verify_euler_genus_curvature_threshold.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true EulerGenusCurvatureThreshold.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q topological-graph suites confirming Euler/apex edge bounds, sharp planar floor 12000, and Lin-Lu-Yau prism curvature 2/3
- Formalized 20 Init-only Lean 4.36.0 theorems including bipartite_tighter_than_simple, apex_bipartite_bound, and planar_threshold_gap_pos (ALL_ZERO_BAD)
