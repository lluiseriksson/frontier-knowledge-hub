# Positive braid knots on and below the line -sigma = b_1/2 (`arXiv:2612.09561`)

- **Cycle:** `#2900` | **Contrib:** `#23665` | **Sweep:** `#26246`
- **Opportunity ID:** `OPP-2026-12-10-26151`
- **Domain:** `Geometric Topology & Knot Theory (math.GT)`
- **Python Verifier (`-W error`):** [`verify_positive_braid_knots.py`](./verify_positive_braid_knots.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c495839320f8a84202711304c1d043ac1785c9f5769175bf717007df46bb3991`
- **Lean 4.36.0 Module:** [`PositiveBraidKnots.lean`](./PositiveBraidKnots.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact R3 canonical fibre symmetrized Seifert matrices and congruence diagonalization over Q on all 7 positive 5- and 6-braid knot counterexamples (gamma_4, E29, K47, K54, K58, K73, K88), reproducing signatures [16, 12, 20, 24, 26, 32, 40], determinants [1, 5, 17, 1, 11, 77, 13], and Feller excess <= 0.

- Verified 3 exact-Q suites constructing canonical Seifert matrices (up to 84x84 for K88) from raw braid strings, confirming -sigma = b1/2 on gamma_4, E29 and -sigma < b1/2 on K47..K88
- Formalized 20 Init-only Lean 4.36.0 theorems including k73_strictly_below_line, feller_excess_neg_iff, and markov_four_strands_excludes_below (ALL_ZERO_BAD)
