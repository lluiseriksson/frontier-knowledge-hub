# Sweep #9301 — Short-Interval Mobius Disjointness N^{5/8+eps} & Mod-12 Zero-Entropy GL_2(Z) Classification (`arXiv:2611.40968`, Cycle #648)

- **Date:** 2026-12-05
- **Paper:** *Mobius disjointness conjecture for Affine linear flow in short intervals*, `arXiv:2611.40968` (`Analytic Number Theory & Ergodic Theory / Sarnak Conjecture`)
- **Contribution:** [#8967 — `contributions/2026-12-05_mobius_short_interval_affine_t2/NOTE.md`](../contributions/2026-12-05_mobius_short_interval_affine_t2/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9331` | **Lemma ID:** `LEM-2026-12-05-333316007`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_mobius_short_interval_affine_t2.py`, `-W error`, 196 exact integer/rational/SymPy checks, sha256 `ad4350e113fd353355f9fe3d0b9ca8578899185eb070f9d3187fa3535a6a2ad8`) + Lean 4.36.0 (`MobiusShortIntervalAffineT2.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `ad4350e113fd353355f9fe3d0b9ca8578899185eb070f9d3187fa3535a6a2ad8`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Short-interval Mobius disjointness (`thm1`, `lem:youlideguji`): linear disjointness of `mu(n)` from zero-entropy affine flows `T(x) = Ax + b` holds on short intervals `(N, N+M]` for `N^{5/8+eps} <= M <= N^{1-eps}` via higher-uniformity progression estimates.
Distal Aoki quotient & unipotent doubling (`sec3`): finite generation of `C_psi` reduces compact abelian groups to `T^r x C`, and doubling `(x_1, x_2) -> (Ax_1 + x_2, x_2)` produces `Phi = W^nu = I + N` (`N^{k+1}=0`) with binomial phase degree `<= k`.
Complete zero-entropy `GL_2(Z)` mod-12 classification (`sec4`): `Delta = t_A^2 - 4 d_A` with `|lambda_i| = 1` admits 6 classes (`(t, d) = (0,-1), (-2,1), (-1,1), (0,1), (1,1), (2,1)`) whose eigenvalue orders `{2, 3, 4, 6}` have `lcm = 12`.
Exact mod-12 Jordan polynomiality & `log^{-B} N` saving (`thm2`): across all 12 residue classes `12q + r`, `a_i` is linear (`Delta^2 = 0`), cumulative translation `d_i` is quadratic (`Delta^3 = 0`), and Jackson trigonometric approximation yields explicit `O(log^{-B} N)` decay on Lipschitz observables on `T^2`.
