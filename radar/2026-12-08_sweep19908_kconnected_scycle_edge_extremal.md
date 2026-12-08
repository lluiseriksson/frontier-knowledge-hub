# Sweep #19908 — Extremal results for k-connected graphs in which every edge or every vertex lies on an s-cycle (`arXiv:2612.11124`, Cycle #1901)

- **Date:** 2026-12-08
- **Paper:** *Extremal results for k-connected graphs in which every edge or every vertex lies on an s-cycle*, `arXiv:2612.11124` (`Extremal Graph Theory & Connectivity (math.CO)`)
- **Contribution:** [#18412 — `contributions/2026-12-08_kconnected_scycle_edge_extremal/NOTE.md`](../contributions/2026-12-08_kconnected_scycle_edge_extremal/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19938` | **Verifier SHA-256:** `f561602da19868f86539884239ad4ab2d8ebc1edb8cb2218122d94320ea9e7a1`
- **Verification:** **CLEAN PASS** — `python -W error verify_kconnected_scycle_edge_extremal.py` -> `CHECKS=202`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true KconnectedScycleEdgeExtremal.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact vertex connectivity & explicit s-cycle edge coverings on cactus, diamond, wheel W_4, and 4-connected circulant C_n^2 graphs matching f(k,n,s) across all 5 regimes
- Formalized 20 Init-only Lean 4.36.0 theorems for (3n+3)/2 = ceil(3n/2)+1 odd-order gap, 2*f(3,n,3) >= 3n+1 (n>=5), and circulant 2rn/2 = rn size (ALL_ZERO_BAD)
