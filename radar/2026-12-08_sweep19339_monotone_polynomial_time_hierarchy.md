# Sweep #19339 — The Monotone Polynomial-Time Hierarchy (`arXiv:2612.11558`, Cycle #1777)

- **Date:** 2026-12-08
- **Paper:** *The Monotone Polynomial-Time Hierarchy*, `arXiv:2612.11558` (`Computational Complexity (cs.CC)`)
- **Contribution:** [#17948 — `contributions/2026-12-08_monotone_polynomial_time_hierarchy/NOTE.md`](../contributions/2026-12-08_monotone_polynomial_time_hierarchy/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19369` | **Verifier SHA-256:** `83cf5068f4a1fdccb61850214c18204b9ee238dc47b417311adefbbc140b24e1`
- **Verification:** **CLEAN PASS** — `python -W error verify_monotone_polynomial_time_hierarchy.py` -> `CHECKS=364`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MonotonePolynomialTimeHierarchy.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Exhaustively verified dualization diamond(x) length doubling and constant Hamming weight antichains, chi_<= and chi_</= monotonicity, and mSigma_2 / mcoNP normal forms
- Formalized 20 Init-only Lean 4.36.0 theorems covering diamond involution, dual antitone ordering, antichain Hamming gap, and alternation size bounds (ALL_ZERO_BAD)
