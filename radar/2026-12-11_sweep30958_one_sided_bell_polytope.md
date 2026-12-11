# Sweep #30958 — An alternative approach to nonlocality: The one-sided Bell polytope (`arXiv:2612.17107`, Cycle #3607)

- **Date:** 2026-12-11
- **Paper:** *An alternative approach to nonlocality: The one-sided Bell polytope*, `arXiv:2612.17107` (`Quantum Physics (quant-ph)`)
- **Contribution:** [#27722 — `contributions/2026-12-11_one_sided_bell_polytope/NOTE.md`](../contributions/2026-12-11_one_sided_bell_polytope/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30418` | **Verifier SHA-256:** `39093f5103b6ef9f27e8a63cfb0b64a6974dbe6890ae4059508e00bfc95f0900`
- **Verification:** **CLEAN PASS** — `python -W error verify_one_sided_bell_polytope.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true OneSidedBellPolytope.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Bell-polytope suites confirming zonotope membership, explicit marginalized q-contradiction, and strict 1/sqrt(3) vs 1/sqrt(2) visibility separation
- Formalized 20 Init-only Lean 4.36.0 theorems including intermediate_visibility_three_fifths, marginalized_q_contradiction, and deterministic_vector_entry_binary (ALL_ZERO_BAD)
