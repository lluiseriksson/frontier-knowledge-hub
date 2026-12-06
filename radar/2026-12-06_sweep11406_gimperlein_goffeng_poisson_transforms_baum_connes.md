# Sweep #11406 — Sharp Heisenberg-Sobolev Mapping of Poisson Transforms & Julg's Baum-Connes Conjecture (`arXiv:2512.10018`, Cycle #964)

- **Date:** 2026-12-06
- **Paper:** *Sharp mapping properties of Poisson transforms and the Baum-Connes conjecture*, `arXiv:2512.10018` (`Noncommutative Geometry, Baum-Connes & Harmonic Analysis`)
- **Contribution:** [#10744 — `contributions/2026-12-06_gimperlein_goffeng_poisson_transforms_baum_connes/NOTE.md`](../contributions/2026-12-06_gimperlein_goffeng_poisson_transforms_baum_connes/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11436` | **Lemma ID:** `LEM-2026-12-06-333316323`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_gimperlein_goffeng_poisson_transforms_baum_connes.py`, `-W error`, 1475 exact real-rank-one Carnot Q=p+2q root multiplicities, Helgason threshold & Heisenberg-Sobolev order drops, sha256 `b936378f10f2e529b78d853351bef6e2087fef036c1fa5eb0a11332c8eb12284`) + Lean 4.36.0 (`GimperleinGoffengPoissonTransformsBaumConnes.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `b936378f10f2e529b78d853351bef6e2087fef036c1fa5eb0a11332c8eb12284`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Sharp Szego Closed-Range Theorem (Theorem 1 / Corollary 2): shows S_V^dagger S_V is a Heisenberg pseudodifferential Knapp-Stein intertwiner of order -2s_V and proves r >= -Re(s)-t/2 for weighted Helgason maps.
- Compactness on Furstenberg Compactification (Theorem 3): proves [S_V, b] extends to W^{-s_V-1/2}_H and is compact, closing Julg's analytic conjecture for Baum-Connes in real rank one.
