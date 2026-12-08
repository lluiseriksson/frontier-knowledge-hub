# The Monotone Polynomial-Time Hierarchy (`arXiv:2612.11558`)

- **Cycle:** `#1777` | **Contrib:** `#17948` | **Sweep:** `#19339`
- **Opportunity ID:** `OPP-2026-12-08-19369`
- **Domain:** `Computational Complexity (cs.CC)`
- **Python Verifier (`-W error`):** [`verify_monotone_polynomial_time_hierarchy.py`](./verify_monotone_polynomial_time_hierarchy.py) — `CHECKS=364`, `OVERALL: ALL PASS`, `CERT_SHA256=83cf5068f4a1fdccb61850214c18204b9ee238dc47b417311adefbbc140b24e1`
- **Lean 4.36.0 Module:** [`lean/MonotonePolynomialTimeHierarchy.lean`](./lean/MonotonePolynomialTimeHierarchy.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Characterizes mPH = closure(posP; exists^diamond, forall^diamond) via dualizing antichain operators diamond(w), proves exists . posP = posP, and simulates negations via posATM machines.

- Exhaustively verified dualization diamond(x) length doubling and constant Hamming weight antichains, chi_<= and chi_</= monotonicity, and mSigma_2 / mcoNP normal forms
- Formalized 20 Init-only Lean 4.36.0 theorems covering diamond involution, dual antitone ordering, antichain Hamming gap, and alternation size bounds (ALL_ZERO_BAD)
