# Sweep #28911 — Simple modules of restricted Lie algebras (`arXiv:2612.08351`, Cycle #3340)

- **Date:** 2026-12-10
- **Paper:** *Simple modules of restricted Lie algebras*, `arXiv:2612.08351` (`Representation Theory / Rings and Algebras (math.RT; math.RA)`)
- **Contribution:** [#25925 — `contributions/2026-12-10_restricted_lie_simple_modules/NOTE.md`](../contributions/2026-12-10_restricted_lie_simple_modules/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28816` | **Verifier SHA-256:** `0a1e5270ef2b2a3c22b3817ed8e5f8ef036c3a15c61f8d9e1ae415d52bf11702`
- **Verification:** **CLEAN PASS** — `python -W error verify_restricted_lie_simple_modules.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RestrictedLieSimpleModules.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact modular-Lie representation suites confirming Jacobson p-map axioms over F_2/F_3, central nilpotence over F_p, and perp codimension 2
- Formalized 20 Init-only Lean 4.36.0 theorems including morita_dimension_shift, orthogonal_perp_dim_complement, and semilinear_shift_preserved (ALL_ZERO_BAD)
