# Sweep #23138 — Create, Duplicate, or Be Eaten: Random-Walk Learning vs. the Pac-Man Attack (`arXiv:2612.10715`, Cycle #2462)

- **Date:** 2026-12-09
- **Paper:** *Create, Duplicate, or Be Eaten: Random-Walk Learning vs. the Pac-Man Attack*, `arXiv:2612.10715` (`Decentralized Random-Walk SGD Staleness & Communication (cs.LG)`)
- **Contribution:** [#20967 — `contributions/2026-12-09_random_walk_staleness_comm/NOTE.md`](../contributions/2026-12-09_random_walk_staleness_comm/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22664` | **Verifier SHA-256:** `350ac89436cdf2524f3261205b5d24a1f7377edcab3719b5cdbf7177099a4809`
- **Verification:** **CLEAN PASS** — `python -W error verify_random_walk_staleness_comm.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RandomWalkStalenessComm.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q stationary walk expectation enclosure, batch staleness averaging, and RW-SGD descent gap checks
- Formalized 20 Init-only Lean 4.36.0 theorems including stationary_convex_upper, rw_sgd_step_descent, and comm_cost_duplication_double (ALL_ZERO_BAD)
