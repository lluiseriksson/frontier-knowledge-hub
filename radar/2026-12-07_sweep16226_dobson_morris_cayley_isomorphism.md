# Sweep #16226 — Block-Fixer Closure & Solvable Cayley Isomorphism (`arXiv:2612.07956`, Cycle #1334)

- **Date:** 2026-12-07
- **Paper:** *Using a new class of group closure on the Cayley Isomorphism problem*, `arXiv:2612.07956` (`math.GR/math.CO`)
- **Contribution:** [#15179 — `contributions/2026-12-07_dobson_morris_cayley_isomorphism/NOTE.md`](../contributions/2026-12-07_dobson_morris_cayley_isomorphism/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16256` | **Lemma ID:** `LEM-2026-12-07-333316693`
- **Verification:** **CLEAN PASS** — 22/22 exact permutation-group, block-system, WStab, and centralizer checks pass (SHA-256 `adc026855a9f7e248fef37a6ccb3ff29eebebb151e68350bc7c76d5396f79df3`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified lem:normal intersections across D_{2n} (n=6,10,12,15): block sizes equal divisors of n, closed under gcd and lcm, all normal.
- Verified lem:solvable blocks contrasting C_2 wr C_3 (no size-3 blocks, >1 regular C_6) vs D_{12} (unique regular C_6).
- Verified wreath stabilizer WStab_G(B), B-fixer system E, lem:p central in C_2 wr C_3, and almost square-free classification.
