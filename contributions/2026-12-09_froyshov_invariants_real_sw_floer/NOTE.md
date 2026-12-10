# Frøyshov invariants in Real Seiberg--Witten Floer theory (`arXiv:2612.09893`)

- **Cycle:** `#2788` | **Contrib:** `#22808` | **Sweep:** `#25244`
- **Opportunity ID:** `OPP-2026-12-09-25149`
- **Domain:** `Low-Dimensional Topology & Gauge Theory, Real Seiberg-Witten Floer Theory (math.GT)`
- **Python Verifier (`-W error`):** [`verify_real_sw_froyshov.py`](./verify_real_sw_froyshov.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=8c4d141fc5d76b71ca3588bafa57a08077fdfd1e670e223286a99475f85d44a8`
- **Lean 4.36.0 Module:** [`lean/RealSWFroyshovInvariants.lean`](./lean/RealSWFroyshovInvariants.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Jo equivariant Brieskorn cobordism cancellation (d(M)=0), Milnor numbers [20, 156] & Dedekind reciprocity [32, 60, 212], and spectrum shift (-3/2).

- Verified 3 exact-Q suites covering Sigma(2,3,11)/Sigma(2,7,27) cobordism sum cancellation (d(M)=0), Dedekind reciprocity [32,60,212], and Z_2 grading shift -3/2
- Formalized 20 Init-only Lean 4.36.0 theorems including joCobSum_eq_zero, specShift_compose, and dedekindRecip_unit_p1 (ALL_ZERO_BAD)
