# Sweep #11453 — Eventually Periodic Resolutions and Integral Group Rings (`arXiv:2510.18748`, Cycle #1011)

- **Date:** 2026-12-06
- **Paper:** *Eventually periodic resolutions with applications to integral group rings*, `arXiv:2510.18748` (`Homological Algebra, Matrix Factorizations & Integral Group Rings`)
- **Contribution:** [#10791 — `contributions/2026-12-06_carroll_eventually_periodic_resolutions/NOTE.md`](../contributions/2026-12-06_carroll_eventually_periodic_resolutions/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11483` | **Lemma ID:** `LEM-2026-12-06-333316370`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_carroll_eventually_periodic_resolutions.py`, `-W error`, 75 checks: exact Z[u,v] matrix factorizations, F_p hypersurface rank-nullity exactness & Z[C_q] norm checks) + Lean 4.36.0 (`CarrollEventuallyPeriodicResolutions.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `d112358916f30233c7d0e782757b95d8891051afcadb2d8b3424e45490a15e94`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Explicit Mapping Cone + Shamash Periodic Tails: extends Eisenbud's dim(R)+1 matrix-factorization periodicity to central quotients S = R/(x) with explicit homotopies.
- Integral Group Rings & Talelli Criterion: establishes eventually periodic resolutions for central quotients of groups of finite cohomological dimension including triangle and punctured-plane braid quotients.
