# Sweep #9299 — Partially Completed Cohomology, U(m+n,m+n) Middle Degree & CM Local-Global Compatibility (`arXiv:2612.01671`, Cycle #646)

- **Date:** 2026-12-05
- **Paper:** *Partially completed cohomology and local-global compatibility over CM fields*, `arXiv:2612.01671` (`Algebraic Number Theory / Shimura Varieties & Completed Cohomology`)
- **Contribution:** [#8965 — `contributions/2026-12-05_cm_partially_completed_cohomology/NOTE.md`](../contributions/2026-12-05_cm_partially_completed_cohomology/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9329` | **Lemma ID:** `LEM-2026-12-05-333316005`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_cm_partially_completed_cohomology.py`, `-W error`, 91 exact SymPy/Fraction checks, sha256 `3a829920c98f070f0f95124b46475b53d39469cf642afe97c17317f3f730c7ae`) + Lean 4.36.0 (`CmPartiallyCompletedCohomology.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `3a829920c98f070f0f95124b46475b53d39469cf642afe97c17317f3f730c7ae`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Unitary middle-degree concentration (`Th: key theorem on middle degree coh`): embedding `Res_{F/F^+} GL_n` inside `Res_{F/F^+} GL_n x U(m, m)` inside `U(m+n, m+n)` isolates degree `d_{m+n} = (m+n)^2 [F^+:Q]` modulo boundary torsion killed by a decomposed-generic `U(m, m)` Hecke operator.
Exact `(n - n_0)` polynomial factorization: both the middle-degree difference `2(n - n_0)(m + n_0)[F^+:Q]` and the Lazard `p`-adic dimension offset `(n - n_0)(4m + n + 3 n_0) Sigma^T` cancel cleanly by `(n - n_0) > 0`.
Intrinsic `[F^+:Q] >= 3` cutoff: when one prime is outside `T` (`Sigma^T >= 1`), requiring `c = Sigma^T / [F^+:Q] < 1/2` forbids `[F^+:Q] <= 2` (`c >= 1/2`) and guarantees explicit integer cutoffs `m > ((n + 3n_0)c - 2n_0) / (2 - 4c)`.
Hodge-Tate shift order (`Res_{F/Q} GL_n -> U(m,m)`): strictly decreasing shifted weights `lambda_{tau,i} + n - i` map coherently into `2m`-tuples preserving integral local-global compatibility without nilpotent ideals.
