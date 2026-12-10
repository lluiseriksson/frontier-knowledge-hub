# Sweep #26246 — Positive braid knots on and below the line -sigma = b_1/2 (`arXiv:2612.09561`, Cycle #2900)

- **Date:** 2026-12-10
- **Paper:** *Positive braid knots on and below the line -sigma = b_1/2*, `arXiv:2612.09561` (`Geometric Topology & Knot Theory (math.GT)`)
- **Contribution:** [#23665 — `contributions/2026-12-10_positive_braid_feller_knots/NOTE.md`](../contributions/2026-12-10_positive_braid_feller_knots/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26151` | **Verifier SHA-256:** `c495839320f8a84202711304c1d043ac1785c9f5769175bf717007df46bb3991`
- **Verification:** **CLEAN PASS** — `python -W error verify_positive_braid_knots.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PositiveBraidKnots.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites constructing canonical Seifert matrices (up to 84x84 for K88) from raw braid strings, confirming -sigma = b1/2 on gamma_4, E29 and -sigma < b1/2 on K47..K88
- Formalized 20 Init-only Lean 4.36.0 theorems including k73_strictly_below_line, feller_excess_neg_iff, and markov_four_strands_excludes_below (ALL_ZERO_BAD)
