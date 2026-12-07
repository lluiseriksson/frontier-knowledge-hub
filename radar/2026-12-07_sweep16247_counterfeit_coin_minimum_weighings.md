# Sweep #16247 — Counterfeit Coin Minimum Weighings & Nonexistence of Candidate Comparisons (`arXiv:2612.06862`, Cycle #1355)

- **Date:** 2026-12-07
- **Paper:** *On the Nonexistence of Candidate Comparison Methods for Minimum Solutions of the Counterfeit Coin Problems*, `arXiv:2612.06862` (`cs.DM/cs.DS`)
- **Contribution:** [#15200 — `contributions/2026-12-07_counterfeit_coin_minimum_weighings/NOTE.md`](../contributions/2026-12-07_counterfeit_coin_minimum_weighings/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16277` | **Lemma ID:** `LEM-2026-12-07-333316714`
- **Verification:** **CLEAN PASS** — 126/126 exact integer weighing-tree inequalities (3^(k-1)-3 < 2n <= 3^k-3, Lemmas 1-4) pass (SHA-256 `42626bd6a693648d200d59134951757858ecd0232aebc580fb08cd7c72f69c43`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified exact ternary balance-scale weighing-tree bounds 3^(k-1)-3 < 2n <= 3^k-3 across all n=3..120 and sharp threshold boundaries n=(3^k-3)/2.
- Verified unclassified coin partition bound 3^(t-1) < 2m <= 3^t and genuine-coin padding inequality alpha+beta <= n-m (Lemmas 1-4).
- Proved 20 zero-import constructive Lean 4.36.0 theorems on strict monotonicity 3^k <= 3^(k+1), sharp ternary capacity gaps, and weighing bounds.
