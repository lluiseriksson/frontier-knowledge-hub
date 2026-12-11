# Sweep #31413 — A class of metathin hypergroups that cannot be realized as association schemes (`arXiv:2612.17086`, Cycle #3617)

- **Date:** 2026-12-11
- **Paper:** *A class of metathin hypergroups that cannot be realized as association schemes*, `arXiv:2612.17086` (`Combinatorics (math.CO); Group Theory (math.GR)`)
- **Contribution:** [#28082 — `contributions/2026-12-11_metathin_hypergroups_nonrealizable/NOTE.md`](../contributions/2026-12-11_metathin_hypergroups_nonrealizable/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30428` | **Verifier SHA-256:** `c035065e341c014d9f63836866c1a8d1d7acaa98fbbf87c65c37a3dd33985622`
- **Verification:** **CLEAN PASS** — `python -W error verify_metathin_hypergroups_nonrealizable.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MetathinHypergroupsNonrealizable.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q hypergroup-obstruction suites confirming F_p^3 thin-residue cardinalities, 2-torsion freedom for p odd, and 3-dimensional alternating bilinear basis
- Formalized 20 Init-only Lean 4.36.0 theorems including odd_characteristic_two_invertible, involution_free_mod3, and vector_dim_three_positive (ALL_ZERO_BAD)
