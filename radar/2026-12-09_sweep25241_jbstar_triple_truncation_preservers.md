# Sweep #25241 — Automatic additivity of surjective truncation preservers (`arXiv:2612.09899`, Cycle #2785)

- **Date:** 2026-12-09
- **Paper:** *Automatic additivity of surjective truncation preservers*, `arXiv:2612.09899` (`Operator Algebras & Jordan Triples, Truncation Preservers (math.OA, math.FA)`)
- **Contribution:** [#22805 — `contributions/2026-12-09_jbstar_triple_truncation_preservers/NOTE.md`](../contributions/2026-12-09_jbstar_triple_truncation_preservers/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25146` | **Verifier SHA-256:** `66149d15f6a6a2340247ddbf189856ec6c87fb001f84118fdf68581c8a4c8d40`
- **Verification:** **CLEAN PASS** — `python -W error verify_jbstar_truncation.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true JBStarTripleTruncation.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact 2x2 Q-matrix suites covering Jordan triple derivation identity, 3 L(x,y) Q(x) = 2 Q(Q(x)(y),x) + Q(x,Q(x)(y)), and projection antisymmetry
- Formalized 20 Init-only Lean 4.36.0 theorems including cube_L_Q_identity, jordan_triple_derivation_scalar, and truncGap_symm_eq (ALL_ZERO_BAD)
