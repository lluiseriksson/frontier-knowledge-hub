# Fermionic Backreaction on Gravitating Electroweak Sphalerons (`arXiv:2612.11452`)

- **Cycle:** `#2153` | **Contrib:** `#18819` | **Sweep:** `#20605`
- **Opportunity ID:** `OPP-2026-12-08-20635`
- **Domain:** `Electroweak Sphalerons & Non-Abelian Gauge Theory (hep-th)`
- **Python Verifier (`-W error`):** [`verify_sphaleron_electroweak_yang_mills_curvature.py`](./verify_sphaleron_electroweak_yang_mills_curvature.py) — `CHECKS=2`, `OVERALL: ALL PASS`, `CERT_SHA256=1f4a410286a8d856df16c81b728827a41330b48a327a01954ad6a23f95aa16ee`
- **Lean 4.36.0 Module:** [`lean/SphaleronElectroweakYangMillsCurvature.lean`](./lean/SphaleronElectroweakYangMillsCurvature.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies SU(2) non-Abelian field strength antisymmetry W^a_{mu nu} = -W^a_{nu mu} and quartic Higgs vacuum coercivity.

- Verified 2 exact-Q 3-color SU(2) gauge field strength configurations and Higgs symmetry-breaking potential bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including ymField_antisymm, higgsPot_nonneg, and higgsPot_eq_zero_of_pos_lam (ALL_ZERO_BAD)
