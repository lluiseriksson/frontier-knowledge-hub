# The F-points of reductive groups with simply connected derived subgroups (`arXiv:2612.09970`)

- **Cycle:** `#2751` | **Contrib:** `#22771` | **Sweep:** `#25207`
- **Opportunity ID:** `OPP-2026-12-09-25112`
- **Domain:** `Representation Theory & Algebraic Groups, F-Points Spinor Sequences (math.RT)`
- **Python Verifier (`-W error`):** [`verify_reductive_fpoints_spinor.py`](./verify_reductive_fpoints_spinor.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=84338349b5bae611d9c0bcc1526eee7283f47abeb9503fb59caa7c4703aeb282`
- **Lean 4.36.0 Module:** [`lean/ReductiveFPointsSpinorSeq.lean`](./lean/ReductiveFPointsSpinorSeq.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies quaternion GSpin_3 spinor-norm multiplicativity (98), GL_2(F_7)/SL_2(F_7) exact sequence indices (2016/1008), and preimage functor laws.

- Verified 3 exact-Q/Z suites covering Cl^0(Q^3) spinor-norm multiplicativity (nu=98), exact GL_2(F_7) subgroups (2016), and fiber intersections
- Formalized 20 Init-only Lean 4.36.0 theorems including gaussNorm_brahmagupta_mul, det2_mul_hom, and fiberIndexSize_additive (ALL_ZERO_BAD)
