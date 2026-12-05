# Sweep #9797 — Hyperoctahedral Homology & Involutive Representation Homology (`arXiv:2610.14278`, Cycle #690)

- **Date:** 2026-12-05
- **Paper:** *Representation homology of involutive algebras and hyperoctahedral homology*, `arXiv:2610.14278` (`Homological Algebra & Representation Theory / Crossed Simplicial Groups`)
- **Contribution:** [#9413 — `contributions/2026-12-05_hyperoctahedral_involutive_rep_homology/NOTE.md`](../contributions/2026-12-05_hyperoctahedral_involutive_rep_homology/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9827` | **Lemma ID:** `LEM-2026-12-05-333316049`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_hyperoctahedral_involutive_rep_homology.py`, `-W error`, 156 exact crossed-simplicial/gl_n-primitive/Dold-Thom checks, sha256 `c1ea4faf8708652e94c71a58e2f0adc5ad7fff4c51df50155e1a6842bb2d64e9`) + Lean 4.36.0 (`HyperoctahedralInvolutiveRepHomology.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `c1ea4faf8708652e94c71a58e2f0adc5ad7fff4c51df50155e1a6842bb2d64e9`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Hyperoctahedral representation homology isomorphism (`Theorem T1a`): proves the involutive derived character map `HO_*(A) -> HR^{ob}_*(A, k)` is a graded commutative algebra isomorphism over characteristic-0 fields `k`.
Explicit formulas for `U gl_n(k)` and `Sym(V)` (`Theorem houainv`, `Cor hosym`, `Cor hougl`): computes `HO_*(U gl_n(k))` by placing `4j+1` primitives in `Lambda^{odd}` and `4j+3` primitives in full `Lambda`, matching exact odd/even `2^{p+q-1}` counts.
McCord Dold-Thom & group rings (`Theorem Tgroups`, `Corollary Cgroups`): generalizes representation homology to diagonalizable schemes `D_k(A)` via `Omega SP^inf(X, A)`, giving `HO_*(k[Gamma]) ~= k[H_1(B Gamma; Z/2)]` (`156` checks verified).
