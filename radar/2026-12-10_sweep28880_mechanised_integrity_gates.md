# Sweep #28880 — Mechanised Integrity Gates for Machine-Generated Papers: An Anti-Fabrication Validator and What It Caught (`arXiv:2612.08443`, Cycle #3309)

- **Date:** 2026-12-10
- **Paper:** *Mechanised Integrity Gates for Machine-Generated Papers: An Anti-Fabrication Validator and What It Caught*, `arXiv:2612.08443` (`AI / Security / Digital Libraries / Logic / Software Engineering (cs.AI; cs.CR; cs.DL; cs.LO; cs.SE)`)
- **Contribution:** [#25894 — `contributions/2026-12-10_mechanised_integrity_gates/NOTE.md`](../contributions/2026-12-10_mechanised_integrity_gates/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28785` | **Verifier SHA-256:** `73829ecbafc13d0f1c4d683430c3959f95a3458e54adae7b17e85c0c8bf6a7d2`
- **Verification:** **CLEAN PASS** — `python -W error verify_mechanised_integrity_gates.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MechanisedIntegrityGates.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q anti-fabrication gate suites confirming zero-block soundness on clean edits and completeness against single-site numeric/decimal perturbations
- Formalized 20 Init-only Lean 4.36.0 theorems including int_match_unique, single_perturbation_nonzero, and completeness_untraced_pos (ALL_ZERO_BAD)
