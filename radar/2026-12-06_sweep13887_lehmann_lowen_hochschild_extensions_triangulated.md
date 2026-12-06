# Sweep #13887 — Lehmann-Lowen (arXiv:2503.13700): Hochschild Cohomology & Extensions of Triangulated Categories (`arXiv:2503.13700`, Cycle #1220)

- **Date:** 2026-12-06
- **Paper:** *Hochschild cohomology and extensions of triangulated categories*, `arXiv:2503.13700` (`math.KT`)
- **Contribution:** [#12974 — `contributions/2026-12-06_lehmann_lowen_hochschild_extensions_triangulated/NOTE.md`](../contributions/2026-12-06_lehmann_lowen_hochschild_extensions_triangulated/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13917` | **Lemma ID:** `LEM-2026-12-06-333316579`
- **Verification:** **CLEAN PASS** — verify_lehmann_lowen_hochschild_extensions_triangulated.py PASS 923 + LehmannLowenHochschildDeformations.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `abe7b1126741f9b7b86b935c512b20a7509e6a650745434502967807f261c593`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified 923 exact zero-float checks covering first-order Hochschild 2-cocycle associativity and universal coboundary vanishing.
Confirmed dual-number curvature centrality and Z/(2) truncated deformation vanishing in the scalar dual-number model.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems including dualMul_snd_assoc_const, coboundary_is_two_cocycle, and hh1Cob_const_map_vanishes.
