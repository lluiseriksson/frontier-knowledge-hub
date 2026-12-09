# Sweep #21658 — Müller-Israel-Stewart versus Langevin description of charm-quark transport in an expanding quark-gluon plasma (`arXiv:2612.11028`, Cycle #2316)

- **Date:** 2026-12-09
- **Paper:** *Müller-Israel-Stewart versus Langevin description of charm-quark transport in an expanding quark-gluon plasma*, `arXiv:2612.11028` (`Relativistic Heavy-Ion QGP & MIS Charm Transport (nucl-th, hep-ph)`)
- **Contribution:** [#19662 — `contributions/2026-12-09_mis_charm_shear_bulk/NOTE.md`](../contributions/2026-12-09_mis_charm_shear_bulk/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-21688` | **Verifier SHA-256:** `7561201b1a2086488daa3747b3ee376d188581c76fc1c687391863919d7a68aa`
- **Verification:** **CLEAN PASS** — `python -W error verify_mis_charm_shear_bulk.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MisCharmShearBulk.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q 3D dissipative stress tensor decompositions confirming traceless shear orthogonality and Frobenius conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including shearBulk_ortho, totFrob9_pythagoras, and three_bulkSq_le_totFrob9 (ALL_ZERO_BAD)
