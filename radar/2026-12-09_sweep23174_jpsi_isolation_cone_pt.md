# Sweep #23174 — Activity around J/psi mesons as a probe of their production mechanism (`arXiv:2612.10654`, Cycle #2498)

- **Date:** 2026-12-09
- **Paper:** *Activity around J/psi mesons as a probe of their production mechanism*, `arXiv:2612.10654` (`Quarkonium QCD Production, Azimuthal Isolation & Splitting Kinematics (hep-ph)`)
- **Contribution:** [#21003 — `contributions/2026-12-09_jpsi_isolation_cone_pt/NOTE.md`](../contributions/2026-12-09_jpsi_isolation_cone_pt/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22700` | **Verifier SHA-256:** `15e67be8d1c312a6274425428a7f88cc298d449c6818844eae12e3c1de620804`
- **Verification:** **CLEAN PASS** — `python -W error verify_jpsi_isolation_cone_pt.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true JpsiIsolationConePt.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q azimuthal underlying-event decomposition, isolation cone momentum ratio, and collinear splitting kernel positivity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including iso_frac_identity, jet_fragment_shift, and prompt_nonprompt_split (ALL_ZERO_BAD)
