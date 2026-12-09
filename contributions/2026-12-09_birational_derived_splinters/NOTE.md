# Birational Derived Splinters and Descendability (`arXiv:2612.10790`)

- **Cycle:** `#2422` | **Contrib:** `#20548` | **Sweep:** `#22654`
- **Opportunity ID:** `OPP-2026-12-09-22244`
- **Domain:** `Birational Derived Splinters & Descendability Index (math.AG, math.AC)`
- **Python Verifier (`-W error`):** [`verify_birational_derived_splinters.py`](./verify_birational_derived_splinters.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=faed13bc9e6b15d4f210dec72dc11758e20e50bafea1eb859475eee4ba46d5dc`
- **Lean 4.36.0 Module:** [`lean/BirationalDerivedSplinters.lean`](./lean/BirationalDerivedSplinters.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies nilpotent ghost descendability index e(f), splitting equivalence delta_f = 0, and birational conductor ideal monotonicity.

- Verified 3 exact-Q nilpotent ghost operator descendability index, splitting equivalence, and birational conductor ideal inclusion checks
- Formalized 20 Init-only Lean 4.36.0 theorems including mbdsSup2_splinter_one, levelSum_ge_sup, and idealGap_triangle (ALL_ZERO_BAD)
