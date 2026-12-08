# The C-parameter at high precision in QCD: from the two-jet region to the Sudakov shoulder (`arXiv:2612.11520`)

- **Cycle:** `#2035` | **Contrib:** `#18546` | **Sweep:** `#20042`
- **Opportunity ID:** `OPP-2026-12-08-20072`
- **Domain:** `Perturbative QCD & Event Shapes (hep-ph)`
- **Python Verifier (`-W error`):** [`verify_qcd_c_parameter_sudakov_shoulder.py`](./verify_qcd_c_parameter_sudakov_shoulder.py) — `CHECKS=6`, `OVERALL: ALL PASS`, `CERT_SHA256=5988a632cdc226f381540dd11420d8dc49072f9e07118e7bd12d00bafcd8eaa7`
- **Lean 4.36.0 Module:** [`lean/QcdCParameterSudakovShoulder.lean`](./lean/QcdCParameterSudakovShoulder.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies massless Minkowski 4-momentum C-parameter vanishing C=0 in 2-jet limit, exact C=3/4 planar Sudakov shoulder, and isotropic 3D octahedral C=1.

- Verified 6 exact-Q null-parton Minkowski C-parameter evaluations, Dalitz identities, Pythagorean 3-4-5 / 7-24-25 planar events, and isotropic C=1
- Formalized 20 Init-only Lean 4.36.0 theorems including minkDot_symm, pyth_7_24_25_null, and dalitzCNum_nonneg (ALL_ZERO_BAD)
