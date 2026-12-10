# Mechanised Integrity Gates for Machine-Generated Papers: An Anti-Fabrication Validator and What It Caught (`arXiv:2612.08443`)

- **Cycle:** `#3309` | **Contrib:** `#25894` | **Sweep:** `#28880`
- **Opportunity ID:** `OPP-2026-12-10-28785`
- **Domain:** `AI / Security / Digital Libraries / Logic / Software Engineering (cs.AI; cs.CR; cs.DL; cs.LO; cs.SE)`
- **Python Verifier (`-W error`):** [`verify_mechanised_integrity_gates.py`](./verify_mechanised_integrity_gates.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=73829ecbafc13d0f1c4d683430c3959f95a3458e54adae7b17e85c0c8bf6a7d2`
- **Lean 4.36.0 Module:** [`MechanisedIntegrityGates.lean`](./MechanisedIntegrityGates.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact integer & half-ULP decimal matching gate Match(x_j, v_k) (eq:match_rule, eq:block_rule), zero false-alarm soundness under meaning-preserving edits (prop:soundness), and single-site integer/decimal perturbation completeness untraced=1, blocks=True (prop:completeness).

- Verified 3 exact-Q anti-fabrication gate suites confirming zero-block soundness on clean edits and completeness against single-site numeric/decimal perturbations
- Formalized 20 Init-only Lean 4.36.0 theorems including int_match_unique, single_perturbation_nonzero, and completeness_untraced_pos (ALL_ZERO_BAD)
