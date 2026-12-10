# Operator monotone functions, the near order, and extensions of the Fong--Tsui theorem (`arXiv:2612.10021`)

- **Cycle:** `#2727` | **Contrib:** `#22747` | **Sweep:** `#25183`
- **Opportunity ID:** `OPP-2026-12-09-25088`
- **Domain:** `Functional Analysis, Operator Monotone & Near Order Inequalities (math.FA)`
- **Python Verifier (`-W error`):** [`verify_operator_monotone_fong_tsui.py`](./verify_operator_monotone_fong_tsui.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e2ce3668f3d27187cd7c0b025c7a53772dfb438f4668ad8aecd3c33974bc54a0`
- **Lean 4.36.0 Module:** [`lean/OperatorMonotoneFongTsui.lean`](./lean/OperatorMonotoneFongTsui.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Loewner resolvent monotonicity x/(1+tx), Furuta exponent domain (1+2r)*beta >= alpha+2r, and HM <= GM <= AM chains.

- Verified 3 exact-Q suites over 12 Loewner resolvent pairs, 22 Furuta exponent triples, and 9 harmonic-geometric-arithmetic mean gaps
- Formalized 20 Init-only Lean 4.36.0 theorems including loewnerDiffNum_exact, amGmGap_identity, and compressDiag_monotone (ALL_ZERO_BAD)
