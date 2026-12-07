# Sweep #15753 — Erdos Problem #881 Counterexample at Order 17 (`arXiv:2612.07791`, Cycle #1306)

- **Date:** 2026-12-07
- **Paper:** *Erdős Problem #881 has a negative answer at order 17*, `arXiv:2612.07791` (`math.CO`)
- **Contribution:** [#14731 — `contributions/2026-12-07_guillabert_camelo_erdos881_order17/NOTE.md`](../contributions/2026-12-07_guillabert_camelo_erdos881_order17/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-15783` | **Lemma ID:** `LEM-2026-12-07-333316665`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`265/265` exact checks, SHA-256 `aaff49a5...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `aaff49a5`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified 265 exact integer checks across exhaustive 5-element B_5 Sidon multisums, 5x+1 growth, and base-20 order-17 vs order-18 DP reachability.
Confirmed h_<= X = h(X U {0}) equivalence and strict private-target separation for all gadget generators.
Formalized 20 zero-axiom Lean 4.36.0 theorems proving B_5 growth domination and universal non-reachability of 17 in 18 summands from {0, 20, 400, 8000}.
