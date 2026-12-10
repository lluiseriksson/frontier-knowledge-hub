# Sweep #27777 — Rate Region of Two-Terminal Source Coding at Low Distortions (`arXiv:2612.09050`, Cycle #3096)

- **Date:** 2026-12-10
- **Paper:** *Rate Region of Two-Terminal Source Coding at Low Distortions*, `arXiv:2612.09050` (`Information Theory (cs.IT)`)
- **Contribution:** [#24986 — `contributions/2026-12-10_two_terminal_low_dist/NOTE.md`](../contributions/2026-12-10_two_terminal_low_dist/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27682` | **Verifier SHA-256:** `9fb1e4a406d268bf129334dc8f6244f1c2476216a6ce97496eb6e93cc5cb9425`
- **Verification:** **CLEAN PASS** — `python -W error verify_two_terminal_low_dist.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TwoTerminalLowDist.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q multiterminal source-coding suites confirming Hamming diagonal distortion condition, midpoint convexity and coordinate monotonicity of F_BT, and corner sum-rate feasibility
- Formalized 20 Init-only Lean 4.36.0 theorems including low_distortion_coincidence, convex_combination_bounds, and bt_polymatroid_sum_from_marginals (ALL_ZERO_BAD)
