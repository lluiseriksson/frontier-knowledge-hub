# Sweep #9799 — Coincidence of Quillen & Sharbly Hopf Structures on Steinberg Homology (`arXiv:2609.38735`, Cycle #692)

- **Date:** 2026-12-05
- **Paper:** *The Quillen and sharbly Hopf algebra structures on Steinberg homology coincide*, `arXiv:2609.38735` (`Algebraic K-Theory & Group Cohomology / Hopf Algebras`)
- **Contribution:** [#9415 — `contributions/2026-12-05_quillen_sharbly_steinberg_hopf/NOTE.md`](../contributions/2026-12-05_quillen_sharbly_steinberg_hopf/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9829` | **Lemma ID:** `LEM-2026-12-05-333316051`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_quillen_sharbly_steinberg_hopf.py`, `-W error`, 118 exact 2^n-split/3^n-coassociativity/counit/antipode checks, sha256 `e0bd41c4c70739773835022b54a90ba0f89ab7ee90db6a9552ad8346be532f8d`) + Lean 4.36.0 (`QuillenSharblySteinbergHopf.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `e0bd41c4c70739773835022b54a90ba0f89ab7ee90db6a9552ad8346be532f8d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Full Hopf algebra equivalence (`Theorem thm:main`): proves the Ash-Miller-Patzt sharbly Hopf structure and the Brown-Chan-Galatius-Payne Quillen `E^1` Hopf structure on `oplus H_k(GL_n(Z); St_n)` are equal across all five operations.
Join and parabolic restriction bridge (`Props prop:product, prop:coproduct`): derives both structures from the Steinberg join `mu: St_m x St_n -> St_{m+n}` and apartment shuffle coproduct `delta[[v_1,...,v_n]] = sum_S sgn(sigma_S) [[v_S]] x [[bar{v}_{S^c}]]`.
Combinatorial shuffle verification: `verify_quillen_sharbly_steinberg_hopf.py` exhaustively checks coassociativity across all `3^n` three-shuffles (`n = 0..6`), left/right counit axioms, and Koszul signs (`118` checks).
