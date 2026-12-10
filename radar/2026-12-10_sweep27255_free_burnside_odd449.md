# Sweep #27255 — The Free Burnside Groups of Odd Exponent I. Exponents at Least 449: An Outline of the Proof (`arXiv:2612.09287`, Cycle #3019)

- **Date:** 2026-12-10
- **Paper:** *The Free Burnside Groups of Odd Exponent I. Exponents at Least 449: An Outline of the Proof*, `arXiv:2612.09287` (`Group Theory (math.GR)`)
- **Contribution:** [#24534 — `contributions/2026-12-10_free_burnside_odd449/NOTE.md`](../contributions/2026-12-10_free_burnside_odd449/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27160` | **Verifier SHA-256:** `b96713f77186cd007a209560802a14d8e14f607d331f7e7543e7bb8b98749bbd`
- **Verification:** **CLEAN PASS** — `python -W error verify_free_burnside_odd449.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FreeBurnsideOdd449.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact combinatorial suites covering odd Burnside cyclic inverses, lem:count87 overlap bounds, and 7-part cover associativity
- Formalized 20 Init-only Lean 4.36.0 theorems including odd_threshold_half_lb, count87_int_bound, and cover_seven_segment_assoc (ALL_ZERO_BAD)
