# Sweep #10305 — Refined Scissors Congruence & Bloch-Wigner Sequences Without -1 a Square (`arXiv:2608.08890`, Cycle #753)

- **Date:** 2026-12-05
- **Paper:** *Remarks on the refined scissors congruence group and the third homology of SL_2*, `arXiv:2608.08890` (`Algebraic K-Theory, Scissors Congruence & Third Homology of SL_2`)
- **Contribution:** [#9843 — `contributions/2026-12-05_refined_scissors_sl2_h3/NOTE.md`](../contributions/2026-12-05_refined_scissors_sl2_h3/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10335` | **Lemma ID:** `LEM-2026-12-05-333316112`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_refined_scissors_sl2_h3.py`, `-W error`, 607 exact Cohn-GE_2/semilocal-mu2/W_A-scissors checks, sha256 `e5cdb137df35e7df8fedac15c8c88f064a5c83c419d1c66d9dff62834b638d44`) + Lean 4.36.0 (`RefinedScissorsSl2H3.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `e5cdb137df35e7df8fedac15c8c88f064a5c83c419d1c66d9dff62834b638d44`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Universal GE_2 without -1 square (`Theorems thm-main-1`, `prp-sm2-sl2-dom`): identifies sharp mu_2(A)={+-1} and I_A^2 otimes mu_2(A) subset ker(gamma) sufficiency conditions.
- Semilocal failure boundary: explains why A = Z/11 x Z/13 x Z/17 with |mu_2(A)| = 8 violates im(gamma) = im(alpha).
- Non-dyadic & Z[1/2] Bloch-Wigner (`Theorems thm-sm2-sl2-local`, `thm-sm2-sl2-g`): completes H_3(SL_2(F), Z) -> RB(F) for all non-dyadic local fields of char != 2 and |G_A| = 4 domains.
