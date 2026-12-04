# Sweep #5187 — MolGPAO: Speculative Octree Funnels & Exact SO(3) Multipole Audit (`arXiv:2611.33985`, Cycle #376)

- **Date:** 2026-12-04
- **Paper:** *MolGPAO: Molecular Generative Pre-trained Autoregressive Octrees with Seamless Speculative Decoding*, `arXiv:2611.33985` (`cs.LG / q-bio.BM / physics.chem-ph`)
- **Contribution:** [#5041 — `contributions/2026-12-04_molgpao_octree/NOTE.md`](../contributions/2026-12-04_molgpao_octree/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5212` | **Lemma ID:** `LEM-2026-12-04-333315736`
- **Verification:** **CLEAN PASS** — python -W error verify_molgpao_octree.py (OVERALL: ALL PASS, ZERO floats; all QM9 eta=1/7 & OE62/GEOM eta=1 funnel tiers, 125 budget + 95 monotone checks, exact quaternion SO(3,Q) multipole/refiner invariance, 21 benchmark checks) + Lean 4.36.0 (20/20 theorems, 0 sorry, 0 warnings, 0 Classical.choice). (SHA-256 `1f00df345054781063c7bd51d0bb499527b413fae0994b4f5855e707ba8b6e36`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Fraction ceiling checks confirm every reported QM9 (10->4->1 .. 74->22->1) and GEOM/OE62 (16->4->1 .. 96->24->1) funnel schedule, 75% Stage-1 KV deallocation, and sparse O(N log N) token dominance.
Quaternion-generated SO(3,Q) transforms verify exact translation gauge invariance, dipole/quadrupole norm invariance, centrosymmetric isomer quadrupole splitting, zero-CoM SE(3) refiner equivariance, and 20 Lean 4.36.0 theorems [6,480/6,480].
