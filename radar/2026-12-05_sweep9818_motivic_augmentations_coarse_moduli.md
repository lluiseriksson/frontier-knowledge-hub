# Sweep #9818 — Coarse Moduli of Motivic Augmentations & K-Theoretic Finiteness Criteria (`arXiv:2609.05670`, Cycle #711)

- **Date:** 2026-12-05
- **Paper:** *Coarse moduli of motivic augmentations*, `arXiv:2609.05670` (`Arithmetic Geometry, Motivic Homotopy & Chabauty-Kim Theory`)
- **Contribution:** [#9434 — `contributions/2026-12-05_motivic_augmentations_coarse_moduli/NOTE.md`](../contributions/2026-12-05_motivic_augmentations_coarse_moduli/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9848` | **Lemma ID:** `LEM-2026-12-05-333316070`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_motivic_augmentations_coarse_moduli.py`, `-W error`, 159 exact finiteness-triple/Witt-Lie/exact-couple/4-line checks, sha256 `f4bc29f14caa571989880e1c5c8a7cf9e2ac3751be5ff6a803f195451c237884`) + Lean 4.36.0 (`MotivicAugmentationsCoarseModuli.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `f4bc29f14caa571989880e1c5c8a7cf9e2ac3751be5ff6a803f195451c237884`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Motivic Chabauty-Kim without a motivic `t`-structure (`Section Sec:Int`): factors `X(Z) -> Aug(C^*(X))` and derives a direct `K`-theoretic finiteness theorem (`r + s + k^{(2)}_2(X) < 4 => |X(Z)| < infty`) for punctured elliptic schemes.
- Coarse & refined representability (`Proposition IN12 / BB37`, `Cor BB45`): proves finite-type affine `Q`-scheme representability of `Aug^n(X)` whenever `pi_2 V^i(Q) = 0` (`dim <= sum_{i=0}^{n-1} dim pi_0 Hom(V_i[1], Q(0))`), extending via presheaf cokernels `Q^i` to `P^2 \setminus` 4 lines (`Q^1 = 0`).
- Abelian-scheme torsor structure (`Theorem IN11`): determines `Aug(L^*)` for a `G_m`-bundle over an abelian scheme `A -> Z` as a trivial `G_m(Z)_Q^v`-torsor over `A(Z)_Q^v`.
