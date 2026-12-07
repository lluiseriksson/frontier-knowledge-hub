# Sweep #17672 — Weighted Dial-a-Ride Approximation & Hardness (`arXiv:2612.06677`, Cycle #1445)

- **Date:** 2026-12-07
- **Paper:** *Approximation Algorithms for Weighted Dial-a-Ride*, `arXiv:2612.06677` (`cs.DS`)
- **Contribution:** [#16525 — `contributions/2026-12-07_weighted_dial_a_ride_approx/NOTE.md`](../contributions/2026-12-07_weighted_dial_a_ride_approx/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17702` | **Lemma ID:** `LEM-2026-12-07-333316804`
- **Verification:** **CLEAN PASS** — 20/20 Lean 4.36.0 zero-axiom theorems + exact Fraction non-metric Dial-a-Ride & Taylor bracket verifier (SHA-256 `25d0ea8bb15e2b3e1066e7d4d8e6e5901e9dd728fa7a8a379b8f123540bc193d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Achieved deterministic (1 - e^{-1/2} - eps)-approximation (CONFIGURATION) on symmetric travel graphs without direct triangle inequality or deadline restriction, beating 1/5 SBP.
Designed deterministic 2/3-approximation (WEIGHTED-TWOCHAIN) on uniform travel times with arbitrary nonnegative revenues by dropping the lightest mod-3 residue class and applying max-weight matching.
Proved APX-hardness threshold 823/824 under P != NP even for uniform travel times and unit revenues.
