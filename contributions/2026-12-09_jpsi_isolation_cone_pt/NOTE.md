# Activity around J/psi mesons as a probe of their production mechanism (`arXiv:2612.10654`)

- **Cycle:** `#2498` | **Contrib:** `#21003` | **Sweep:** `#23174`
- **Opportunity ID:** `OPP-2026-12-09-22700`
- **Domain:** `Quarkonium QCD Production, Azimuthal Isolation & Splitting Kinematics (hep-ph)`
- **Python Verifier (`-W error`):** [`verify_jpsi_isolation_cone_pt.py`](./verify_jpsi_isolation_cone_pt.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=15e67be8d1c312a6274425428a7f88cc298d449c6818844eae12e3c1de620804`
- **Lean 4.36.0 Module:** [`lean/JpsiIsolationConePt.lean`](./lean/JpsiIsolationConePt.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies transverse-activity decomposition X(C) = X_UE + X_HR + X_Rad, fractional cone isolation p_T ratio, and DGLAP splitting positivity (1+z^2)/(1-z).

- Verified 3 exact-Q azimuthal underlying-event decomposition, isolation cone momentum ratio, and collinear splitting kernel positivity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including iso_frac_identity, jet_fragment_shift, and prompt_nonprompt_split (ALL_ZERO_BAD)
