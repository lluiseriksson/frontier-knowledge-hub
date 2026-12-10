# Sweep #28327 — General linear groups over Leavitt path algebras: Normal structure and isomorphisms (`arXiv:2612.08788`, Cycle #3201)

- **Date:** 2026-12-10
- **Paper:** *General linear groups over Leavitt path algebras: Normal structure and isomorphisms*, `arXiv:2612.08788` (`Rings and Algebras (math.RA)`)
- **Contribution:** [#25456 — `contributions/2026-12-10_leavitt_gln_normal/NOTE.md`](../contributions/2026-12-10_leavitt_gln_normal/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28232` | **Verifier SHA-256:** `fa7007ba58872174f203523dc42b9862c35b6f8e492084edba78f0a7ff3b0409`
- **Verification:** **CLEAN PASS** — `python -W error verify_leavitt_gln_normal.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LeavittGlnNormal.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q GL_n(L) structure suites confirming unit-determinant Steinberg commutators, congruence sandwich conjugation, and Bezout stable-rank witness
- Formalized 20 Init-only Lean 4.36.0 theorems including steinberg_transvection_commutator, sandwich_norm_inclusion, and normal_subgroup_conjugate_id (ALL_ZERO_BAD)
