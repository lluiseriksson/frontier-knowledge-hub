# Sweep #28900 — Upper bound on the protected zero-mode degeneracy in chirally stacked multilayer graphene (`arXiv:2612.08403`, Cycle #3329)

- **Date:** 2026-12-10
- **Paper:** *Upper bound on the protected zero-mode degeneracy in chirally stacked multilayer graphene*, `arXiv:2612.08403` (`Mesoscale & Nanoscale Physics / Mathematical Physics (cond-mat.mes-hall; math-ph)`)
- **Contribution:** [#25914 — `contributions/2026-12-10_chiral_graphene_zero_mode_cap/NOTE.md`](../contributions/2026-12-10_chiral_graphene_zero_mode_cap/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28805` | **Verifier SHA-256:** `512a096fb85c1f930aa716244b2765d5766b3160d9e76783c29ff18e6ec058c0`
- **Verification:** **CLEAN PASS** — `python -W error verify_chiral_graphene_zero_mode_cap.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ChiralGrapheneZeroModeCap.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q condensed-matter suites confirming triangular degeneracy cap residual across N=1..9, Dirac anticommutation 25*I_2, and Peierls flux -1/4
- Formalized 20 Init-only Lean 4.36.0 theorems including chiral_zero_mode_triangular_cap, zero_mode_cap_residual, and vector_potential_gauge_shift (ALL_ZERO_BAD)
