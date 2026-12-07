# Sweep #16705 — Two-Apex Structure & Extremal |E| <= 5n-15 for K_7-Minor-Free Graphs (`arXiv:2612.07532`, Cycle #1368)

- **Date:** 2026-12-07
- **Paper:** *Large seven-connected graphs with no K_7 minor are two-apex*, `arXiv:2612.07532` (`math.CO`)
- **Contribution:** [#15628 — `contributions/2026-12-07_seven_connected_k7_minor_free/NOTE.md`](../contributions/2026-12-07_seven_connected_k7_minor_free/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16735` | **Lemma ID:** `LEM-2026-12-07-333316727`
- **Verification:** **CLEAN PASS** — 156/156 exact K_2+H extremal 5n-15, deg-7 Euler & low-contact checks pass (SHA-256 `32e580fc0476c5992726dabfbac47a833b8ca02cfb26353d56044fc6076ccfd9`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Constructed explicit 5-connected planar triangulations H (icosahedron & double-antiprism family k=5..15) and verified G = K_2 + H attains exact |E(G)| = 5n - 15 (cor:edges) with >= 12 degree-7 vertices adjacent to both apexes (cor:deg8).
- Verified Euler's 1-apex impossibility gap 3(n-1) - (3(n-1)-6) = 6 > 0 for simple 7-connected graphs.
- Verified lem:low-contact 97 * 2^|A| component bounds and lem:single-vortex-surgery base 12 * 18^2 = 3888 plus 20 zero-axiom constructive Lean 4.36.0 theorems.
