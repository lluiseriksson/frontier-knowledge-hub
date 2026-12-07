# Sweep #17199 — Lattice Rectangle Blackouts (`arXiv:2612.06440`, Cycle #1417)

- **Date:** 2026-12-07
- **Paper:** *The maximum size of a blackout that keeps every lattice rectangle identifiable*, `arXiv:2612.06440` (`math.CO, math.NT`)
- **Contribution:** [#16087 — `contributions/2026-12-07_blackout_lattice_rectangles/NOTE.md`](../contributions/2026-12-07_blackout_lattice_rectangles/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17229` | **Lemma ID:** `LEM-2026-12-07-333316776`
- **Verification:** **CLEAN PASS** — verify_blackout_lattice_rectangles.py exhausted all 110 rectangles in 4x6 grid verifying the 10-point valid blackout and tilted swap collision (SHA-256 `9322f0370527bbd8b13ac0b7c47e35256b05cd50ec5cd6740f59714b24629aee`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Formalized parity bounds `qh_even_formula` (`(2k)^2/4 = k^2`) and `qh_odd_formula` (`(2k+1)^2/4 = k(k+1)`), row bound monotonicity, and threshold separations `5 <= h <= 12` in zero-axiom Lean 4.36.0.
- Exhaustively checked all `110` positive-area (axis + tilted) rectangles of `4 x 6`, verifying the optimal `10`-blackout (`f(4,6) = 10`) distinguishes all `110`.
- Verified exact white-corner collision `(4, 2)` between tilted `{(1,3),(2,4),(4,2),(3,1)}` and axis `{4,5} x {1,2}` after column swap.
