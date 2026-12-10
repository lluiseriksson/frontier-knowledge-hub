# Sweep #29385 — An Intrinsically Active Ordered Phase on a Tree (`arXiv:2612.15477`, Cycle #3369)

- **Date:** 2026-12-10
- **Paper:** *An Intrinsically Active Ordered Phase on a Tree*, `arXiv:2612.15477` (`Statistical Mechanics (cond-mat.stat-mech); Disordered Systems and Neural Networks (cond-mat.dis-nn); Cellular Automata and Lattice Gases (nlin.CG)`)
- **Contribution:** [#26304 — `contributions/2026-12-10_cayley_tree_active_order/NOTE.md`](../contributions/2026-12-10_cayley_tree_active_order/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29290` | **Verifier SHA-256:** `a5c00a2a9faeab0d15d96b5cb0bcd2eeb25ddd9bfbf1ea7af7f4548b48360cb9`
- **Verification:** **CLEAN PASS** — `python -W error verify_cayley_tree_active_order.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CayleyTreeActiveOrder.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q nonequilibrium statistical-mechanics suites confirming Cayley tree cardinality conservation, nonreciprocal error erosion, and hierarchical timescale scaling
- Formalized 20 Init-only Lean 4.36.0 theorems including parent_error_eroded_when_r_lt_k, stretched_exponent_power_monotone, and aligned_field_magnitude (ALL_ZERO_BAD)
