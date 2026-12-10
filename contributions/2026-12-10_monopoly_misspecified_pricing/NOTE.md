# Monopoly Pricing when Consumers Use a Misspecified Model (`arXiv:2612.09213`)

- **Cycle:** `#3043` | **Contrib:** `#24558` | **Sweep:** `#27279`
- **Opportunity ID:** `OPP-2026-12-10-27184`
- **Domain:** `Theoretical Economics (econ.TH)`
- **Python Verifier (`-W error`):** [`verify_monopoly_misspecified.py`](./verify_monopoly_misspecified.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=1c0180240173f05b0f974916d29b3a2f9da394ee8afae8bbaed065cb14a11c78`
- **Lean 4.36.0 Module:** [`MonopolyMisspecifiedPricing.lean`](./MonopolyMisspecifiedPricing.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies closed-form misspecified belief FOC theta*(m, lambda) boundedness and endpoint limits 1/2 and 1/m_1 eq:linmisfoc, pBNE IC/IR price polytope constraints for menus (0,2) and (2,2), and constant-truth profit dominance.

- Verified 3 exact-Q microeconomic suites covering FOC belief weights across experimentation rates, IC/IR polytopes, and constant-truth bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including linmisfoc_le_one_cleared, pure_strategy_dominates_mix, and constant_truth_profit_bound (ALL_ZERO_BAD)
