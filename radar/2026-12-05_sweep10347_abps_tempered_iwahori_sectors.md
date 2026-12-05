# Sweep #10347 — Projective & Suspension Geometries in Tempered Iwahori-Spherical Sectors of p-adic Bn, Cn, Dn (`arXiv:2607.07525`, Cycle #795)

- **Date:** 2026-12-05
- **Paper:** *Geometry and topology of the tempered Iwahori-spherical representations of a split semisimple p-adic group*, `arXiv:2607.07525` (`p-adic Representation Theory, ABPS Conjecture & Equivariant K-Theory`)
- **Contribution:** [#9885 — `contributions/2026-12-05_abps_tempered_iwahori_sectors/NOTE.md`](../contributions/2026-12-05_abps_tempered_iwahori_sectors/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10377` | **Lemma ID:** `LEM-2026-12-05-333316154`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_abps_tempered_iwahori_sectors.py`, `-W error`, 385 exact signed-cycle-partition/D4-table/dyadic-Betti checks, sha256 `e59dffc524963253da9a380570bac0e1082fe35e5a7b6cfdb3ff41f1ae2e15e2`) + Lean 4.36.0 (`AbpsTemperedSectors.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `e59dffc524963253da9a380570bac0e1082fe35e5a7b6cfdb3ff41f1ae2e15e2`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Real projective & cone sectors: uncovers RP^3 in Spin(18,F), Cone(RP^2) in Spin(12,F), and Sigma RP^3 in Spin(32,F)/HSpin+-(32,F).
- Exact homotopy sector classification & dyadic fix: characterizes all non-homotopy-equivalent dual sectors and proves Z[1/2]-dyadic homotopy equivalence universally.
- D4 triality & C*-K-theory ranks: computes K_0(A(G)) tensor C = C^{33} (Spin(8), PSO(8)) vs C^{30} (SO(8), HSpin+-(8)).
