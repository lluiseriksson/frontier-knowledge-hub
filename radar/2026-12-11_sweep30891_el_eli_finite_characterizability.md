# Sweep #30891 — Finite Characterizability of EL and ELI Ontologies (`arXiv:2612.17234`, Cycle #3540)

- **Date:** 2026-12-11
- **Paper:** *Finite Characterizability of EL and ELI Ontologies*, `arXiv:2612.17234` (`Artificial Intelligence (cs.AI); Logic in Computer Science (cs.LO)`)
- **Contribution:** [#27655 — `contributions/2026-12-11_el_eli_finite_characterizability/NOTE.md`](../contributions/2026-12-11_el_eli_finite_characterizability/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30351` | **Verifier SHA-256:** `9b98fd356f20af7e66a42703483906a6c641ba6cdd9fcc090f095ec782d98cf2`
- **Verification:** **CLEAN PASS** — `python -W error verify_el_eli_finite_characterizability.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ElEliFiniteCharacterizability.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q description-logic suites confirming 2-element simulation dual completeness, pointed-vs-unpointed ELI separation, and frontier polynomial degree
- Formalized 20 Init-only Lean 4.36.0 theorems including simulation_dual_two_elements, left_atomic_el_finite_characterizable, and pointed_lift_ge_nonpointed (ALL_ZERO_BAD)
