# Rate Region of Two-Terminal Source Coding at Low Distortions (`arXiv:2612.09050`)

- **Cycle:** `#3096` | **Contrib:** `#24986` | **Sweep:** `#27777`
- **Opportunity ID:** `OPP-2026-12-10-27682`
- **Domain:** `Information Theory (cs.IT)`
- **Python Verifier (`-W error`):** [`verify_two_terminal_low_dist.py`](./verify_two_terminal_low_dist.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9fb1e4a406d268bf129334dc8f6244f1c2476216a6ce97496eb6e93cc5cb9425`
- **Lean 4.36.0 Module:** [`TwoTerminalLowDist.lean`](./TwoTerminalLowDist.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Berger-Tung inner and Wagner-Anantharam outer inclusion bounds th-BT/th-WA, supporting functional convexity/monotonicity lem-FBT, and diagonal distortion eq:distortion-diagonal.

- Verified 3 exact-Q multiterminal source-coding suites confirming Hamming diagonal distortion condition, midpoint convexity and coordinate monotonicity of F_BT, and corner sum-rate feasibility
- Formalized 20 Init-only Lean 4.36.0 theorems including low_distortion_coincidence, convex_combination_bounds, and bt_polymatroid_sum_from_marginals (ALL_ZERO_BAD)
