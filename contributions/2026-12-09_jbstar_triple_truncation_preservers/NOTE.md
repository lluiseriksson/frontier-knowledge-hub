# Automatic additivity of surjective truncation preservers (`arXiv:2612.09899`)

- **Cycle:** `#2785` | **Contrib:** `#22805` | **Sweep:** `#25241`
- **Opportunity ID:** `OPP-2026-12-09-25146`
- **Domain:** `Operator Algebras & Jordan Triples, Truncation Preservers (math.OA, math.FA)`
- **Python Verifier (`-W error`):** [`verify_jbstar_truncation.py`](./verify_jbstar_truncation.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=66149d15f6a6a2340247ddbf189856ec6c87fb001f84118fdf68581c8a4c8d40`
- **Lean 4.36.0 Module:** [`lean/JBStarTripleTruncation.lean`](./lean/JBStarTripleTruncation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 2x2 Jordan triple derivation axiom (-2437/207360), cubic L(x,y)Q(x) operator identity (56891/360000), and projection antisymmetry (1/2).

- Verified 3 exact 2x2 Q-matrix suites covering Jordan triple derivation identity, 3 L(x,y) Q(x) = 2 Q(Q(x)(y),x) + Q(x,Q(x)(y)), and projection antisymmetry
- Formalized 20 Init-only Lean 4.36.0 theorems including cube_L_Q_identity, jordan_triple_derivation_scalar, and truncGap_symm_eq (ALL_ZERO_BAD)
