# Sweep #11418 — Saturated Descent and Log Syntomic Cohomology of Truncated Polynomials & Coordinate Axes (`arXiv:2512.02886`, Cycle #976)

- **Date:** 2026-12-06
- **Paper:** *Log syntomic cohomology of truncated polynomials and coordinate axes*, `arXiv:2512.02886` (`Prismatic/Syntomic Cohomology, Log Geometry & Motivic Homotopy`)
- **Contribution:** [#10756 — `contributions/2026-12-06_park_ostvaer_log_syntomic_cohomology/NOTE.md`](../contributions/2026-12-06_park_ostvaer_log_syntomic_cohomology/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11448` | **Lemma ID:** `LEM-2026-12-06-333316335`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_park_ostvaer_log_syntomic_cohomology.py`, `-W error`, 292 exact log Cartier C^{-1} isomorphism mod p on (F_p[x]/x^e, N), Witt lengths W_{ei-1} & Gysin balance checks, sha256 `7afa6cbd6a1a2b9c13d8602378e72b3bfd17fa2fe70fd23dacddd6277983bef6`) + Lean 4.36.0 (`ParkOstvaerLogSyntomicCohomology.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `7afa6cbd6a1a2b9c13d8602378e72b3bfd17fa2fe70fd23dacddd6277983bef6`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Free-Log Saturated Descent & Cartier Smoothness (Sections 1-4): simplifies saturated descent to free monoids via log Cartier smoothness and realizes Z_p^{syn}(i), logTHH, and logTC inside logSH(pt_N).
- Coordinate Axes & Truncated Polynomials (Abstract & Section 7): determines Z_p^{syn}(i) and logTC explicitly via Tate-Gysin splitting and Witt W_{ei-1}(k) summands.
