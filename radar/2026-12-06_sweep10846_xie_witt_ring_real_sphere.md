# Sweep #10846 — Integral Brumfiel Isomorphism W(S^n) ~= KO(S^n_R) Solving Knebusch's 1970s Problem (`arXiv:2604.17580`, Cycle #849)

- **Date:** 2026-12-06
- **Paper:** *The Witt ring of the real sphere*, `arXiv:2604.17580` (`Witt Rings, Quadratic Forms, Clifford Algebras & Real Algebraic Geometry`)
- **Contribution:** [#10297 — `contributions/2026-12-06_xie_witt_ring_real_sphere/NOTE.md`](../contributions/2026-12-06_xie_witt_ring_real_sphere/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10876` | **Lemma ID:** `LEM-2026-12-06-333316208`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_xie_witt_ring_real_sphere.py`, `-W error`, 99 exact rational-sphere Clifford-idempotent/trace/Bott checks, sha256 `f0f70a2c72b8e2b0e74b72860a4e906c080ec70f74b44c6b118798b2b63272d4`) + Lean 4.36.0 (`XieWittRingRealSphere.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `f0f70a2c72b8e2b0e74b72860a4e906c080ec70f74b44c6b118798b2b63272d4`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Integral Brumfiel isomorphism (Theorem thm:solution-to-Knebusch): W(S^n) ~= KO(S^n_R) <- K_0(S^n) holds integrally without inverting 2.
- 8-fold Bott classification (Theorem thm:main): settles 2-torsion for all n >= 3 (Z+Z_2 for n=1,2; Z+Z for n=4,8; Z otherwise mod 8).
- Clifford generator (Formula eq:Phi, Lemma lem:Pntheta): ker(Phi) carries non-degenerate positive trace form restrictions.
