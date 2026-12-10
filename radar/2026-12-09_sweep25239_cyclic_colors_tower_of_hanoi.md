# Sweep #25239 — Cyclic-Colors Tower of Hanoi (`arXiv:2612.09902`, Cycle #2783)

- **Date:** 2026-12-09
- **Paper:** *Cyclic-Colors Tower of Hanoi*, `arXiv:2612.09902` (`Combinatorics & Graph Algorithms, Cyclic-Colors Tower of Hanoi (math.CO)`)
- **Contribution:** [#22803 — `contributions/2026-12-09_cyclic_colors_tower_of_hanoi/NOTE.md`](../contributions/2026-12-09_cyclic_colors_tower_of_hanoi/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25144` | **Verifier SHA-256:** `88c4384c93c11670c922d977fa12a314acae121b2a519f7ae04a1e8733ebf8bc`
- **Verification:** **CLEAN PASS** — `python -W error verify_cyclic_hanoi.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CyclicColorsHanoi.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact combinatorial suites covering coupled recurrences x_{n+1}=2(x_n+x_{n-1}) & D_n, exhaustive 3^n state-space BFS distances [1,5,15], and 2-adic divisibility
- Formalized 20 Init-only Lean 4.36.0 theorems including cyclicD_from_rec_0N2, cyclicD_plus_half_eq_xnp1_sub1, and hanoiStdStep_strictMono (ALL_ZERO_BAD)
