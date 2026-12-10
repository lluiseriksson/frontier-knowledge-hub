# A BLO-type John-Nirenberg space and maximal functions (`arXiv:2612.08476`)

- **Cycle:** `#3296` | **Contrib:** `#25881` | **Sweep:** `#28867`
- **Opportunity ID:** `OPP-2026-12-10-28772`
- **Domain:** `Functional Analysis (math.FA)`
- **Python Verifier (`-W error`):** [`verify_blo_john_nirenberg.py`](./verify_blo_john_nirenberg.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a49565d462ba69d2de38eef086de6acf042caba38d595b7dc71d6d624dc59cf1`
- **Lean 4.36.0 Module:** [`BloJohnNirenberg.lean`](./BloJohnNirenberg.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies median L1 optimality 16/5 <= 18/5 (eq:median), BMO oscillation triangle constant <= 2 fint|f - c| (eq:oscillationconst), BLO oscillation domination 18/5 <= 2*4 = 8 (eq:oscillationlower), and dyadic maximal pointwise domination M^d f >= f (propo-inclusions).

- Verified 3 exact-Q harmonic/functional-analysis suites confirming median vs mean L1 oscillation 16/5 <= 18/5, BLO upper bound 8, and dyadic maximal domination
- Formalized 20 Init-only Lean 4.36.0 theorems including triangle_osc_shift, blo_oscillation_nonneg, and median_l1_dominates_mean (ALL_ZERO_BAD)
