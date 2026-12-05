# Sweep #10357 — Explicit Unitary Generators for Real K-Theory of Spheres with Arbitrary Involutions (`arXiv:2607.00298`, Cycle #805)

- **Date:** 2026-12-05
- **Paper:** *The Real K-Theory of the Sphere with an Arbitrary Involution*, `arXiv:2607.00298` (`Real C*-Algebra K-Theory, KR-Theory & Equivariant Spheres`)
- **Contribution:** [#9895 — `contributions/2026-12-05_boersema_sphere_real_k_involution/NOTE.md`](../contributions/2026-12-05_boersema_sphere_real_k_involution/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10387` | **Lemma ID:** `LEM-2026-12-05-333316164`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_boersema_sphere_real_k_involution.py`, `-W error`, 120 exact KO(R)-8-period/signature-shift/stereographic checks, sha256 `39620672fd515eea37a7164ad3d1797a287fa925613fb91a2cd3143552810904`) + Lean 4.36.0 (`BoersemaSphereRealKInvolution.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `39620672fd515eea37a7164ad3d1797a287fa925613fb91a2cd3143552810904`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Complete involution unitary classification: finishes all fixed-point signatures (a>0) complementing the antipodal (a=0) case.
- Explicit d<=3 generator catalog: gives concrete symmetric unitaries for all nontrivial KO classes in topological dimensions d<=3.
- Suspension inductive generator g_{a,b}: produces the fundamental K^CR/KO_*(R)-module generator across all sphere dimensions d>0.
