# Sweep #10303 — Subgroup-Stack Torsors & Galois Actions on Geometric Fixed Point Spectra (`arXiv:2608.14510`, Cycle #751)

- **Date:** 2026-12-05
- **Paper:** *On Galois extensions of geometric fixed point spectra*, `arXiv:2608.14510` (`Spectral Algebraic Geometry, TMF & Galois Extensions`)
- **Contribution:** [#9841 — `contributions/2026-12-05_galois_geom_fixed_pts_tmf/NOTE.md`](../contributions/2026-12-05_galois_geom_fixed_pts_tmf/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10333` | **Lemma ID:** `LEM-2026-12-05-333316110`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_galois_geom_fixed_pts_tmf.py`, `-W error`, 54 exact Inj/Aut=Sub/Dedekind-psi/simple-group<500 checks, sha256 `1dd61e4e2ffb767bb597f864d24c3a734a966df25a2f0f5df52630e8936803cc`) + Lean 4.36.0 (`GaloisGeomFixedPtsTmf.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `1dd61e4e2ffb767bb597f864d24c3a734a966df25a2f0f5df52630e8936803cc`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Affine flat subgroup torsor (`Theorem main_geometric`): realizes Inj(K^v, G) / Aut(K^v) = Sub(K^v, G) cleanly by discarding the zero-homomorphism stabilizer.
- Unification of cyclotomic & modular Galois extensions (`Theorems main_algebraic`, `cor:galois_from_torsor`): recovers GL_1(Z/n) and GL_2(Z/n) Galois covers for KU and TMF.
- Equivariant Perf pullbacks: yields Mayer-Vietoris localizing invariant sequences for equivariant K-theory of all p-groups and finite nonabelian simple groups of order < 500.
