# Sweep #28394 — Geometrothermodynamics and thermodynamic topology of the Kerr-Bertotti-Robinson black hole (`arXiv:2612.08569`, Cycle #3268)

- **Date:** 2026-12-10
- **Paper:** *Geometrothermodynamics and thermodynamic topology of the Kerr-Bertotti-Robinson black hole*, `arXiv:2612.08569` (`General Relativity and Quantum Cosmology (gr-qc)`)
- **Contribution:** [#25523 — `contributions/2026-12-10_kerr_br_geometrothermo/NOTE.md`](../contributions/2026-12-10_kerr_br_geometrothermo/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28299` | **Verifier SHA-256:** `e25dcadfaa4ebd2df5ff9c0b36819ad28f1968244f8bbc5db38eb72ee04d78f6`
- **Verification:** **CLEAN PASS** — `python -W error verify_kerr_br_geometrothermo.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true KerrBrGeometrothermo.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q black-hole thermodynamics suites confirming Kerr-BR metric P_0 rationalization, sub-extremal horizon domain, and area-ratio limit
- Formalized 20 Init-only Lean 4.36.0 theorems including p0_invariant_polynomial_identity, i2_below_i1, and subextremal_discriminant_pos (ALL_ZERO_BAD)
