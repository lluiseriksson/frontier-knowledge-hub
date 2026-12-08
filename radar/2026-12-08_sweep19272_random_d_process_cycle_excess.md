# Sweep #19272 — Non-Contiguity of Random d-Process (d >= 31) via Correlated Edge-Time Powers (`arXiv:2612.10804`, Cycle #1710)

- **Date:** 2026-12-08
- **Paper:** *An excess of cycles in the random d-process*, `arXiv:2612.10804` (`Probabilistic Combinatorics & Random Graphs (math.CO, math.PR)`)
- **Contribution:** [#17881 — `contributions/2026-12-08_random_d_process_cycle_excess/NOTE.md`](../contributions/2026-12-08_random_d_process_cycle_excess/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19302` | **Lemma ID:** `LEM-2026-12-08-333317069`
- **Verification:** **CLEAN PASS** — python -W error verify_random_d_process_cycle_excess.py -> CHECKS=689/689, OVERALL: ALL PASS; lean -DwarningAsError=true RandomDProcessCycleExcess.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `fd237010abb4be5f9255d23db12855438e2e8e55ee094068d3ca05e12bf27b9f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact integer verification across all degrees 31 <= d <= 528 of (d-1) A^2 (Q_0 - P_0)^2 > (B Q_0 - A P_0)^2, plus d=31 witness (8082150/1475297)^2 - 30 = 26111476230/2176501238209 > 0
Exact rational verification for d >= 529 Taylor truncation e^{12/13} > 5449/2197 giving 3434112/3405625 > 1, linear observable failure Corr(X,Y) = 3/(d+5) for d <= 100, and Gamma-Uniform moment identities
Formalized d=31 integer threshold, rational analytic separation, (k-1)^2 < k^2 sqrt-bracket, log-convexity step, and Poisson pg bound across 20 Lean 4.36.0 theorems
