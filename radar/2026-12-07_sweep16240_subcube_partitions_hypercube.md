# Sweep #16240 — Hypercube Subcube Partitions, Matchings & Kraft Volume Law (`arXiv:2612.06977`, Cycle #1348)

- **Date:** 2026-12-07
- **Paper:** *On some problems of subcube partitions*, `arXiv:2612.06977` (`math.CO`)
- **Contribution:** [#15193 — `contributions/2026-12-07_subcube_partitions_hypercube/NOTE.md`](../contributions/2026-12-07_subcube_partitions_hypercube/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16270` | **Lemma ID:** `LEM-2026-12-07-333316707`
- **Verification:** **CLEAN PASS** — 7/7 exact exhaustive bitmask partition, Q_4 matching, and exponent-rate checks pass (SHA-256 `f8af0cbe61ffb0fc4c3802f9d960776be163df3d3d3c86e6a12c728715bb19fb`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Exhaustively enumerated all subcube partitions of {0,1}^d for d=1,2,3 (f(1)=2, f(2)=8, f_{1,2}(2)=3, R_2=1, f_1(3)=9, f_2(3)=3) verifying sum 2^dim = 2^d on every partition.
- Exhaustively enumerated all 272 1-dimensional perfect matchings f_1(4) in Q_4.
- Verified Corollary cor:alphabet exact rational maximum r/q^r at r in {1,2} for q=2 (1/2) and r=1 for q>=3.
