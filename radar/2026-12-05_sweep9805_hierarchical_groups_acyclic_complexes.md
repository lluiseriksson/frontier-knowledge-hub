# Sweep #9805 — Acyclic Complexes & Gorenstein Dimensions over Hierarchical Groups bar{F} (`arXiv:2609.36823`, Cycle #698)

- **Date:** 2026-12-05
- **Paper:** *Complexes of modules over hierarchical groups*, `arXiv:2609.36823` (`Homological Algebra & Group Cohomology / Gorenstein Dimensions`)
- **Contribution:** [#9421 — `contributions/2026-12-05_hierarchical_groups_acyclic_complexes/NOTE.md`](../contributions/2026-12-05_hierarchical_groups_acyclic_complexes/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9835` | **Lemma ID:** `LEM-2026-12-05-333316057`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_hierarchical_groups_acyclic_complexes.py`, `-W error`, 144 exact Maschke/circulant/syzygy-period checks, sha256 `e16cf8de6d30b8ac55740cff06404f59b98470c209a9332f7cb539b16f219087`) + Lean 4.36.0 (`HierarchicalGroupsAcyclicComplexes.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `e16cf8de6d30b8ac55740cff06404f59b98470c209a9332f7cb539b16f219087`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Hierarchical contractibility criterion (`Main Theorem`): characterizes when every acyclic complex of projective `kG`-modules over `G in bar{F}` is contractible in terms of invertibility of finite subgroup orders in `k` and contractibility over `k`.
Rational and torsion-free integral consequences (`Abstract`, `Secs 2-4`): establishes contractibility over `QG` for all `G in bar{F}` and over `ZG` for torsion-free `G in bar{F}`, proving `Gpd = pd` and pure acyclicity of flat acyclic complexes.
Maschke & periodic resolution checks: `verify_hierarchical_groups_acyclic_complexes.py` checks `144` exact relations on averaging idempotents, `C_m` norm complexes, and circulant projections.
