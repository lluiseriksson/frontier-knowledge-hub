# Sweep #16725 — Capacitated Sum of Radii: FPT & Hardness Bounds (`arXiv:2612.07177`, Cycle #1388)

- **Date:** 2026-12-07
- **Paper:** *Capacitated Sum of Radii: Improved FPT Approximations and Hardness Bounds*, `arXiv:2612.07177` (`cs.DS`)
- **Contribution:** [#15648 — `contributions/2026-12-07_capacitated_sum_of_radii_fpt_hardness/NOTE.md`](../contributions/2026-12-07_capacitated_sum_of_radii_fpt_hardness/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16755` | **Lemma ID:** `LEM-2026-12-07-333316747`
- **Verification:** **CLEAN PASS** — 4849/4849 exact regular-graph hardness I_{G,p}, {1,2,3}-metric & opt=1+3p-2q checks pass (SHA-256 `bbe8f8fd613f184da653e8f3540ae147a5157e71c7b2dcb857e79f4142e57796`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified uniform-capacity client balance |E| + p|E| + (p+1)d = (p+1)(|E|+d) = ku and exact {1,2,3}-metric triangle inequalities for the reduction I_{G,p} (sec:hardness).
- Exhaustively checked opt(I_{G,p}) = 1 + 3p - 2*min{p, alpha(G)} (lem:two-capacity) against brute-force alpha(G) on d-regular graphs C4, C5, K4, K3,3, cube Q3 (opt=4 at p=3), and Petersen.
- Verified soft-capacitated cost decomposition and threshold factor invariants, plus 20 zero-axiom constructive Lean 4.36.0 theorems.
