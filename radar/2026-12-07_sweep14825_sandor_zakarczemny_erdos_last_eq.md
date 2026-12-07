# Sweep #14825 — Erdos' Last Equation Bounds (`arXiv:2611.20799`, Cycle #1268)

- **Date:** 2026-12-07
- **Paper:** *Some notes on Erdos' last equation*, `arXiv:2611.20799` (`math.NT`)
- **Contribution:** [#13862 — `contributions/2026-12-07_sandor_zakarczemny_erdos_last_eq/NOTE.md`](../contributions/2026-12-07_sandor_zakarczemny_erdos_last_eq/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-14855` | **Lemma ID:** `LEM-2026-12-07-333316627`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`72/72` exhaustive backtracking & divisor-pair ELE(h,n) checks, SHA-256 `df3e6cb7...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `df3e6cb7`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exhaustively computed solution counts for h=1, n=2..14 (`H1_SOL_COUNTS=[2,6,8,8,17,14,19,27,25,15,33,16,30]`) and verified every solution satisfies Theorem 2, 3, and 4(1)-(2) upper bounds.
Checked the divisor characterization d_1*d_2 = 2n^2 - 2n yielding x_{n-1} at h=1 and verified strict attainability for n <= 14.
Formalized 20 zero-axiom Lean 4.36.0 theorems proving universal extremal solutions for all n >= 2, h >= 0, helper inequality l <= 2^(l-1), and divisor-pair identity.
