# Sweep #25183 — Operator monotone functions, the near order, and extensions of the Fong--Tsui theorem (`arXiv:2612.10021`, Cycle #2727)

- **Date:** 2026-12-09
- **Paper:** *Operator monotone functions, the near order, and extensions of the Fong--Tsui theorem*, `arXiv:2612.10021` (`Functional Analysis, Operator Monotone & Near Order Inequalities (math.FA)`)
- **Contribution:** [#22747 — `contributions/2026-12-09_operator_monotone_fong_tsui/NOTE.md`](../contributions/2026-12-09_operator_monotone_fong_tsui/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25088` | **Verifier SHA-256:** `e2ce3668f3d27187cd7c0b025c7a53772dfb438f4668ad8aecd3c33974bc54a0`
- **Verification:** **CLEAN PASS** — `python -W error verify_operator_monotone_fong_tsui.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true OperatorMonotoneFongTsui.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites over 12 Loewner resolvent pairs, 22 Furuta exponent triples, and 9 harmonic-geometric-arithmetic mean gaps
- Formalized 20 Init-only Lean 4.36.0 theorems including loewnerDiffNum_exact, amGmGap_identity, and compressDiag_monotone (ALL_ZERO_BAD)
