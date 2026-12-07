# Sweep #17188 — Distorted Vietoris-Rips Homology (`arXiv:2612.07813`, Cycle #1406)

- **Date:** 2026-12-07
- **Paper:** *Vietoris-Rips complexes on distorted distances*, `arXiv:2612.07813` (`math.AT, math.PR`)
- **Contribution:** [#16076 — `contributions/2026-12-07_distorted_vr_complexes/NOTE.md`](../contributions/2026-12-07_distorted_vr_complexes/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17218` | **Lemma ID:** `LEM-2026-12-07-333316765`
- **Verification:** **CLEAN PASS** — verify_distorted_vr_complexes.py verified GF(2) Betti-1 homology reduction, persistent maximal-edge cycles, and exact rational coupling threshold delta = 1/20 (SHA-256 `93a736573398ace195c90b4857eeecb1ba9acdfaa8ecb8dab27c0ec1dc80194f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Formalized F_2 triangle boundary cancellation `triBdSum = false`, clique edge replacement, and subcomplex maximal-edge inheritance (`hasCommonNeighbor = false`).
- Verified forest edge ceiling `acyclicCap m < e` (`e >= m >= 1`) forcing a non-bounding 1-cycle when `>= m` maximal edges persist across `K_1 <= K_2`.
- Verified rational coupling parameter `delta = 1 - c^2 d / eps^2` and exact `GF(2)` `H_1` witnesses on coupled clique subcomplexes.
