# Sweep #19309 — q,t-Characters via Shuffle Algebras and Functional Reflection Uniqueness (`arXiv:2612.11690`, Cycle #1747)

- **Date:** 2026-12-08
- **Paper:** *q,t-Characters via Shuffle Algebras and Functional Reflection Uniqueness*, `arXiv:2612.11690` (`Representation Theory, Quantum Groups & Algebraic Combinatorics (math.RT, math.QA)`)
- **Contribution:** [#17918 — `contributions/2026-12-08_shuffle_algebra_qt_characters/NOTE.md`](../contributions/2026-12-08_shuffle_algebra_qt_characters/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19339` | **Verifier SHA-256:** `eb8a049f1d6785b3bfbff1f60c56d0da243aeccdf2ef943f8832b57f67d7311d`
- **Verification:** **CLEAN PASS** — `python -W error verify_shuffle_algebra_qt_characters.py` -> `CHECKS=52`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ShuffleAlgebraQtCharacters.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Z[t^{+/-1}, r] Laurent reflection identity P(t^-1, r) = P(t, r*t^2) on centered pairs (t^{-b-k} + t^{-b+k}) r^b and uniqueness from P(t,r) - P(t^-1,r) across 25 negative-t pairs
- Checked t=1 specialization compatibility with ring multiplication (recovering classical q-characters) and vanishing-order filtration monotonicity
- Formalized 20 Init-only Lean 4.36.0 theorems on reflection involution symmetry, Axiom 3' degree matching, additivity of shuffleShift, and negative/positive Laurent support disjointness (ALL_ZERO_BAD)
