# Sweep #9843 — Integral Homology & Rank Formulas for SL_2(Z[1/n]) via Bruhat-Tits Trees (`arXiv:2608.25633`, Cycle #736)

- **Date:** 2026-12-05
- **Paper:** *The integral homology of SL_2(Z[1/n])*, `arXiv:2608.25633` (`Group Homology, Arithmetic Groups & Bruhat-Tits Buildings`)
- **Contribution:** [#9459 — `contributions/2026-12-05_sl2_z_inv_n_homology/NOTE.md`](../contributions/2026-12-05_sl2_z_inv_n_homology/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9873` | **Lemma ID:** `LEM-2026-12-05-333316095`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_sl2_z_inv_n_homology.py`, `-W error`, 404 exact Gamma_0(n)/Euler-char/H_1-torsion/H_3-rank checks, sha256 `222245c20b0b2658e51f5c6dcaae1e9901457c2b41375cd4ade3068c5e36a1df`) + Lean 4.36.0 (`Sl2ZInvNHomology.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `222245c20b0b2658e51f5c6dcaae1e9901457c2b41375cd4ade3068c5e36a1df`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Bruhat-Tits hypercube spectral sequence: diagonal SL_2(Z[1/n])-action on prod_{p|n} B_p produces a spectral sequence with Gamma_0 stabilizers.
- Explicit rank & H_3 formula (`Corollary r(pq)`): determines exact rank(H_3(SL_2(Z[1/(pq)]), Z)) = r(pq) - 2r(p) - 2r(q) + 1 when p or q in {2,3,5,7,13}.
- Complete H_1 abelianization (`Theorem teo: calculation H1`): derives H_1(SL_2(Z[1/n]), Z) via new spectral-sequence induction.
