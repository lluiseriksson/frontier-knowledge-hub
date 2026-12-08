# q,t-Characters via Shuffle Algebras and Functional Reflection Uniqueness (`arXiv:2612.11690`)

- **Cycle:** `#1747` | **Contrib:** `#17918` | **Sweep:** `#19309`
- **Opportunity ID:** `OPP-2026-12-08-19339`
- **Domain:** `Representation Theory, Quantum Groups & Algebraic Combinatorics (math.RT, math.QA)`
- **Python Verifier (`-W error`):** [`verify_shuffle_algebra_qt_characters.py`](./verify_shuffle_algebra_qt_characters.py) — `CHECKS=52`, `OVERALL: ALL PASS`, `CERT_SHA256=eb8a049f1d6785b3bfbff1f60c56d0da243aeccdf2ef943f8832b57f67d7311d`
- **Lean 4.36.0 Module:** [`lean/ShuffleAlgebraQtCharacters.lean`](./lean/ShuffleAlgebraQtCharacters.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Constructs shuffle-algebra q,t-characters using vanishing-order filtration tau_x - 2d, satisfying Axiom 3' identity P(t^-1,r) = P(t,r*t^2) and disjoint-support bar uniqueness.

- Verified exact Z[t^{+/-1}, r] Laurent reflection identity P(t^-1, r) = P(t, r*t^2) on centered pairs (t^{-b-k} + t^{-b+k}) r^b and uniqueness from P(t,r) - P(t^-1,r) across 25 negative-t pairs
- Checked t=1 specialization compatibility with ring multiplication (recovering classical q-characters) and vanishing-order filtration monotonicity
- Formalized 20 Init-only Lean 4.36.0 theorems on reflection involution symmetry, Axiom 3' degree matching, additivity of shuffleShift, and negative/positive Laurent support disjointness (ALL_ZERO_BAD)
