# Minimax Round Complexity of Delayed First-Order Methods for Monotone Variational Inequalities (`arXiv:2612.09460`)

- **Cycle:** `#2946` | **Contrib:** `#24091` | **Sweep:** `#26737`
- **Opportunity ID:** `OPP-2026-12-10-26642`
- **Domain:** `Optimization, Variational Inequalities & Numerical Analysis (math.OC; math.FA; math.NA)`
- **Python Verifier (`-W error`):** [`verify_delayed_vi_rounds.py`](./verify_delayed_vi_rounds.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=98ba6027af67a71bccfcfb4256e427cadbd6464f740491fc365e74b470d04a54`
- **Lean 4.36.0 Module:** [`DelayedMonotoneVIRounds.lean`](./DelayedMonotoneVIRounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies delayed Minty-gap/residual minimax complexity n_N = floor((N-1)/(2*tau)) eq:headlineupper / eq:headlinelower, residual-gap dominance lem:resgap via Cauchy-Schwarz and normal-cone monotonicity, and spaced query emulation prop:emulation.

- Verified 3 exact-Q suites covering delayed minimax round ratios, monotone skew-affine operator Minty gaps, and spaced schedules r_j = (j-1)*tau + 1
- Formalized 20 Init-only Lean 4.36.0 theorems including cauchy_schwarz_2d, normal_cone_shift_bound, and skew_operator_monotonicity_2d (ALL_ZERO_BAD)
