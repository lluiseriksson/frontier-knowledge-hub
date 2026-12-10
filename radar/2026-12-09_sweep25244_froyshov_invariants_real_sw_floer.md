# Sweep #25244 — Frøyshov invariants in Real Seiberg--Witten Floer theory (`arXiv:2612.09893`, Cycle #2788)

- **Date:** 2026-12-09
- **Paper:** *Frøyshov invariants in Real Seiberg--Witten Floer theory*, `arXiv:2612.09893` (`Low-Dimensional Topology & Gauge Theory, Real Seiberg-Witten Floer Theory (math.GT)`)
- **Contribution:** [#22808 — `contributions/2026-12-09_froyshov_invariants_real_sw_floer/NOTE.md`](../contributions/2026-12-09_froyshov_invariants_real_sw_floer/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25149` | **Verifier SHA-256:** `8c4d141fc5d76b71ca3588bafa57a08077fdfd1e670e223286a99475f85d44a8`
- **Verification:** **CLEAN PASS** — `python -W error verify_real_sw_froyshov.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RealSWFroyshovInvariants.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering Sigma(2,3,11)/Sigma(2,7,27) cobordism sum cancellation (d(M)=0), Dedekind reciprocity [32,60,212], and Z_2 grading shift -3/2
- Formalized 20 Init-only Lean 4.36.0 theorems including joCobSum_eq_zero, specShift_compose, and dedekindRecip_unit_p1 (ALL_ZERO_BAD)
