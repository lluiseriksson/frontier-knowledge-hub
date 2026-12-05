# Sweep #9283 — SQLution: Complete Functional U-Expression & Rank SQL Equivalence (`arXiv:2611.28516`, Cycle #630)

- **Date:** 2026-12-05
- **Paper:** *Bound to be Complete: Efficient Verification for SQL Equivalence via U-Expressions (arXiv:2611.28516)*, `arXiv:2611.28516` (`Databases & Formal Verification / SMT Decision Procedures`)
- **Contribution:** [#8949 — `contributions/2026-12-05_sqlution_uexpr_completeness/NOTE.md`](../contributions/2026-12-05_sqlution_uexpr_completeness/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9313` | **Lemma ID:** `LEM-2026-12-05-333315989`
- **Verification:** **CLEAN PASS** — OVH Python (python -W error verify_sqlution_uexpr_completeness.py) passed 667 exact bag-multiplicity U-expression, LIMIT/OFFSET rank-rewrite, Order-Case-2 singleton, and projection-distributive checks (`CERT_SHA256=1ab87546a4c2549b16dbc2443936effd9c7ca69fb0f24c45040cceefce005e9c`); Lean 4.36.0 (`SqlutionUexprCompleteness.lean`) typechecked 20 theorems cleanly with -DwarningAsError=true and 0 forbidden axioms. (SHA-256 `1ab87546a4c2549b16dbc2443936effd9c7ca69fb0f24c45040cceefce005e9c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Functional bag-multiplicity verifier confirmed self-join LIMIT m OFFSET n rank-rewrite equivalence exhaustively across array sizes 1..8 and both sort directions (667 total checks).
Verified Order-Case-2 singleton ambiguity invariant (unique output list permutation iff distinct tuple count <= 1), union-all projection distributivity, and motivating counterexample f_1(row)=2 != 1=f_2(row).
Lean 4 SqlutionUexprCompleteness.lean typechecked 20 theorems (0 bad axioms, CERT_SHA256 1ab87546a4c2549b16dbc2443936effd9c7ca69fb0f24c45040cceefce005e9c).
