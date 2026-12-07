# Sweep #17178 — 7-Located 5-Systolic Complexes & Dwheels (`arXiv:2612.07284`, Cycle #1396)

- **Date:** 2026-12-07
- **Paper:** *7-located 5-systolic groups are biautomatic*, `arXiv:2612.07284` (`math.GR/math.GT`)
- **Contribution:** [#16066 — `contributions/2026-12-07_seven_located_five_systolic_groups/NOTE.md`](../contributions/2026-12-07_seven_located_five_systolic_groups/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17208` | **Lemma ID:** `LEM-2026-12-07-333316755`
- **Verification:** **CLEAN PASS** — 64/64 exact (k,ell)-dwheel boundary, 7-location classification & Gauss-Bonnet checks pass (SHA-256 `deb8f81a5c220c9424ad76c9d95bd9a8a12ca63c8fb85598f6cce47c30fd8191`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified Definition def:dwheel planar boundary length k+ell-4 vs non-planar k+ell-3 across k,ell >= 5.
- Exhaustively confirmed Remark p.7 classification: in locally 5-large complexes with |dW| <= 7, (k,ell) in {(5,5), (5,6)} and (5,6)-dwheels are necessarily planar.
- Verified discrete Gauss-Bonnet curvature Sum_{int}(6-deg) + Sum_{bdry}(4-deg) = 6 and triangulated disk 3F + |dD| = 2E on (5,5)- and (5,6)-dwheel minimal disks, plus 20 zero-axiom constructive Lean 4.36.0 theorems.
