# Cross-Sarymsakov Conditions for Ergodicity of Nonlinear Markov Chains (`arXiv:2612.09423`)

- **Cycle:** `#2964` | **Contrib:** `#24109` | **Sweep:** `#26755`
- **Opportunity ID:** `OPP-2026-12-10-26660`
- **Domain:** `Probability Theory & Nonlinear Markov Chains (math.PR)`
- **Python Verifier (`-W error`):** [`verify_cross_sarymsakov.py`](./verify_cross_sarymsakov.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=04811fa7ee9d2509ceb361f0b8141166d89dfcc53e513c9145f3ad6c67890610`
- **Lean 4.36.0 Module:** [`CrossSarymsakovMarkov.lean`](./CrossSarymsakovMarkov.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies simplex invariance under density-dependent transitions eq:intromodel / eq:simplex, positive Cross-Sarymsakov Dobrushin overlap lem:uniform, and Lipschitz ergodic contraction 0 <= 1 - b + ell < 1 cor:bounds.

- Verified 3 exact-Q suites covering 5-step nonlinear Markov simplex trajectories, 3x3 cross-Sarymsakov Dobrushin coefficients, and contraction gaps
- Formalized 20 Init-only Lean 4.36.0 theorems including simplex_preserve_2d, dobrushin_overlap_witness_pos, and contraction_rate_lt_one (ALL_ZERO_BAD)
