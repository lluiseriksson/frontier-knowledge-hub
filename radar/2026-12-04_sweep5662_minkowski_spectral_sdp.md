# Sweep #5662 — Minkowski Spectral Function SDP Bounds & Lukacs Audit (`arXiv:2612.04614`, Cycle #408)

- **Date:** 2026-12-04
- **Paper:** *Experiences with optimization-based methods for extracting properties of Minkowski spectral functions from Euclidean lattice data*, `arXiv:2612.04614` (`hep-lat`)
- **Contribution:** [#5498 — `contributions/2026-12-04_minkowski_spectral_sdp/NOTE.md`](../contributions/2026-12-04_minkowski_spectral_sdp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5687` | **Lemma ID:** `LEM-2026-12-04-333315768`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `a1f6aff6a36f6da783236fd8cfccd5c4fbec37dca4f84dc2e9aa08cc1ba6e8bd`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact 2N+1-moment Hankel singularity and Hermite-Lukacs zero-gap primal-dual collapse across two rational two-pole correlator benchmarks (763/3600 and 8513239/11197440).
Audited DeGrand lines 507-508 Lukacs [0,1] block-degree prescription (+2 even / +3 odd overshoot) against true Lukacs dimensions [4,3,8] (k=15, p=14) in Sec 3.2, plus flagged missing lambda_{it} on line 288 and missing norm square on line 322.
Verified exponential heavy-state suppression (3/4)^t_min down to 6561/65536 and constructive Schur-complement ellipsoid equivalence in 20 pure Lean 4.36.0 theorems (0 Classical.choice).
