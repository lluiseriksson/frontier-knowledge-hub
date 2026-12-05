# Sweep #9316 — Pre-Bloch & Bloch Groups over Local Rings with Residue Field F_2 (`arXiv:2611.16635`, Cycle #663)

- **Date:** 2026-12-05
- **Paper:** *The Bloch group of local rings with residue field of 2 elements*, `arXiv:2611.16635` (`Algebraic K-Theory & Scissors Congruence / Local Rings`)
- **Contribution:** [#8982 — `contributions/2026-12-05_bloch_group_f2_octahedra/NOTE.md`](../contributions/2026-12-05_bloch_group_f2_octahedra/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9346` | **Lemma ID:** `LEM-2026-12-05-333316022`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_bloch_group_f2_octahedra.py`, `-W error`, 146 exact F_2-local octahedron/square-class/Z_2n checks, sha256 `48b7be54fc55269f2633fe85bca7d5bc9ec27e6a09e8f1f325b0a4846be2b8c4`) + Lean 4.36.0 (`BlochGroupF2Octahedra.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `48b7be54fc55269f2633fe85bca7d5bc9ec27e6a09e8f1f325b0a4846be2b8c4`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Octahedral fix for `W_A = empty` (`sec` 1-2): over local rings with residue field `F_2` (`Z/2^n Z`, `Z_2`), every unit `u` is odd so `u - 1` is non-invertible, rendering standard 5-term Bloch generators `[u]` empty; triples in the complete tripartite sphere `S(A)` with `(8, 12, 6)` faces/edges/vertices recover `PF_tilde(A)`.
Universal constant `3*D_A = 0` (`Theorem` in intro): comparing signed face boundary differences `p1 - p2 = s1 - s2` across adjacent octahedra isolates a canonical constant `D_A` killed by `3`, yielding exact presentations of `K_3^{ind}(A)` modulo `Z_2`.
Explicit 2-adic square-class profile (`Z/2^n Z`): for `n >= 3`, `(Z/2^n Z)^x / ((Z/2^n Z)^x)^2 ~ (Z/2Z)^2` of order `4` (representatives `{1, 3, 5, 7}` mod `8`), while `|(A/m)^x| = 1` leaves nontrivial `S(A)` sphere size `(|m| - 1)^3` (`1` for `Z/8Z`, `27` for `Z/16Z`).
Direct link to `K_3^{ind}` scissors congruence (`K_3(A)`): removes the long-standing `F_2` exception in Suslin's Bloch group sequence `0 -> K_3^{ind}(A) -> ...`.
