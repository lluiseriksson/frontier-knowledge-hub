# Sweep #14827 — G_0 of Affine Toric Varieties (`arXiv:2406.05562`, Cycle #1270)

- **Date:** 2026-12-07
- **Paper:** *G_0 of affine, simplicial toric varieties*, `arXiv:2406.05562` (`math.KT`)
- **Contribution:** [#13864 — `contributions/2026-12-07_shen_g0_affine_simplicial_toric/NOTE.md`](../contributions/2026-12-07_shen_g0_affine_simplicial_toric/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-14857` | **Lemma ID:** `LEM-2026-12-07-333316629`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`44/44` GL(2/3,Z) cone reduction & Smith Normal Form checks, SHA-256 `f6fafb21...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `f6fafb21`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified constructive GL(2,Z) and GL(3,Z) simplicial cone reduction (Lemmas 3.1 & 4.3) and Smith Normal Form invariant factors on scrambled 2D and 3D cones.
Reproduced exact determinant |delta| and cyclic factors of A^1(X) plus |A^2(X)| | |delta| divisibility across all 8 Section 5 SageMath 3-fold examples (delta in {8, 21, 27, 45, 65, 77, 133}).
Formalized 20 zero-axiom Lean 4.36.0 theorems covering SL(2,Z) shear invariance, dual-cone pairing preservation, BGQ exact sequence ranks, and Section 5 numerical identities.
