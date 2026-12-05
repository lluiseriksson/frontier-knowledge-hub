# Sweep #7896 — Beyond Optimality: Hyperoptimal Strategies in Concurrent Games (`arXiv:2611.39856`, Cycle #554)

- **Date:** 2026-12-05
- **Paper:** *Beyond Optimality: Hyperoptimal Strategies in Concurrent Games*, `arXiv:2611.39856` (`Concurrent Recursive Games / Game Theory / Verification Complexity`)
- **Contribution:** [#7628 — `contributions/2026-12-05_hyperoptimal_concurrent_games/NOTE.md`](../contributions/2026-12-05_hyperoptimal_concurrent_games/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-7926` | **Lemma ID:** `LEM-2026-12-05-333315914`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float cert PASS (`TOTAL_CHECKS=253`) + Lean 4.36.0 (`20` thms, `0 sorry`, `0` bad axioms) (SHA-256 `65e9a0f74f181146b4367d7bcd7bfd4a94ed75ad8da44340e710aec03872a704`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
20 zero-axiom constructive Lean 4.36.0 theorems formalizing absorbing geometric series, constraint linearity, relint zero-forcing, non-negative value no-hyperoptimality, binary survival prefix sums, explosive-snowballs P=[1/2,1] counterexample, and ETR certificate chains
Verified 253 pure-stdlib exact Fraction checks validating Hide-or-Run (v=-1) vs Explosive Snowballs (v=-1/2) polytopes, conditional mixture probabilities, relint perturbations, and 5-condition negative recursive certificates
Recorded explicit LP and ETR/PSPACE reductions alongside Etessami-Yannakakis square-root-sum hardness reduction on safety games with almost-sure absorption
