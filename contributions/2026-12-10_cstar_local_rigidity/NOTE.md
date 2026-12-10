# Local and 2-Local Rigidity on C*-Algebras (`arXiv:2612.09527`)

- **Cycle:** `#2921` | **Contrib:** `#23686` | **Sweep:** `#26267`
- **Opportunity ID:** `OPP-2026-12-10-26172`
- **Domain:** `Functional Analysis & Operator Algebras (math.FA)`
- **Python Verifier (`-W error`):** [`verify_cstar_rigidity.py`](./verify_cstar_rigidity.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=8de360c25bbe4deb1dc42fc498268f9df5ecc862420506d3833e7f5a68b8d9e6`
- **Lean 4.36.0 Module:** [`CStarLocalRigidity.lean`](./CStarLocalRigidity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies inner derivation trace-skew symmetry Tr(XF(Y)) = -Tr(YF(X)) eq:trace-skew, block compression lifts s_E lem:matrix-lift, compression kernel annihilation eq:compression-invariance, and weak-2-local derivation linearity consistency.

- Verified 3 exact-Q matrix-algebra suites over M_3(Q) and M_4(Q) covering trace-skew pairings, isometric lift sections c_E o s_E = id, and Leibniz product rules
- Formalized 20 Init-only Lean 4.36.0 theorems including tr2_mul_comm, tr2_comm_zero, derivation_on_unit_zero, and derivation_neg_law (ALL_ZERO_BAD)
