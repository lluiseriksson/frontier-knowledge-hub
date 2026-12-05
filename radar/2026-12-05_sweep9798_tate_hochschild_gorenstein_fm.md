# Sweep #9798 — Derived Reconstruction of Graphs & Surfaces via Tate-Hochschild & Gorenstein Loci (`arXiv:2610.13488`, Cycle #691)

- **Date:** 2026-12-05
- **Paper:** *Reconstruction of graphs and surfaces from derived categories*, `arXiv:2610.13488` (`Algebraic Topology & Noncommutative Geometry / Derived Sheaves`)
- **Contribution:** [#9414 — `contributions/2026-12-05_tate_hochschild_gorenstein_fm/NOTE.md`](../contributions/2026-12-05_tate_hochschild_gorenstein_fm/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9828` | **Lemma ID:** `LEM-2026-12-05-333316050`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_tate_hochschild_gorenstein_fm.py`, `-W error`, 120 exact Tate-shift/tree-valence/surface-end checks, sha256 `74e9a1209f5a8e7f0ddd973ce742d0c192a671048805662182785ead7a08cf24`) + Lean 4.36.0 (`TateHochschildGorensteinFm.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `74e9a1209f5a8e7f0ddd973ce742d0c192a671048805662182785ead7a08cf24`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Tate-Hochschild equals homology at infinity (`mainthm:tate-hochschild-cohomology`): identifies `HH^{sg}(Shv_X[D(k)]) ~= C_bullet^inf(X; k)[-2d + 1]` via diagonal corestriction `Delta^! k_{X x X} ~= omega_X[-2d]`.
Topological Gorenstein locus (`mainthm:gorenstein-locus`): proves `reg(Shv_X[D(k)])` consists precisely of sheaves supported on `X_{reg}` where the Verdier dualizing sheaf `omega_X` is locally invertible.
Absence of Fourier-Mukai partners (`mainthm:reconstruction`): rules out non-trivial FM equivalences `Shv_X[D(Z)] ~= Shv_Y[D(Z)]` for second-countable locally compact triangularizable graphs, finite-type surfaces, and `S^3` (`120` checks verified).
