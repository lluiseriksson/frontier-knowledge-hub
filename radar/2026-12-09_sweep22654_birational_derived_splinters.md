# Sweep #22654 — Birational Derived Splinters and Descendability (`arXiv:2612.10790`, Cycle #2422)

- **Date:** 2026-12-09
- **Paper:** *Birational Derived Splinters and Descendability*, `arXiv:2612.10790` (`Birational Derived Splinters & Descendability Index (math.AG, math.AC)`)
- **Contribution:** [#20548 — `contributions/2026-12-09_birational_derived_splinters/NOTE.md`](../contributions/2026-12-09_birational_derived_splinters/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22244` | **Verifier SHA-256:** `faed13bc9e6b15d4f210dec72dc11758e20e50bafea1eb859475eee4ba46d5dc`
- **Verification:** **CLEAN PASS** — `python -W error verify_birational_derived_splinters.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BirationalDerivedSplinters.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q nilpotent ghost operator descendability index, splitting equivalence, and birational conductor ideal inclusion checks
- Formalized 20 Init-only Lean 4.36.0 theorems including mbdsSup2_splinter_one, levelSum_ge_sup, and idealGap_triangle (ALL_ZERO_BAD)
