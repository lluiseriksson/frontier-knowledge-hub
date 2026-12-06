# Sweep #14350 — Heine-Spitzweck-Verdugo (arXiv:2410.07846): Equivalence of Real Algebraic K-Theory Frameworks (`arXiv:2410.07846`, Cycle #1238)

- **Date:** 2026-12-06
- **Paper:** *An equivalence between two frameworks for real algebraic K-theory*, `arXiv:2410.07846` (`math.KT`)
- **Contribution:** [#13407 — `contributions/2026-12-06_heine_spitzweck_verdugo_real_k_equivalence/NOTE.md`](../contributions/2026-12-06_heine_spitzweck_verdugo_real_k_equivalence/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-14380` | **Lemma ID:** `LEM-2026-12-06-333316597`
- **Verification:** **CLEAN PASS** — verify_heine_spitzweck_verdugo_real_k_equivalence.py PASS 766/766 + HeineSpitzweckVerdugoRealK.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `d8417fc3fd7525dcd6dffff1c5d593ea42240b310592fdbbcb0a7169dcb1add2`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified 766/766 exact checks covering edgewise subdivision [2n+1], involution symmetry under simplicial real faces e(d_k), and Arr[n] cell counts.
Confirmed fixed-point-freeness via odd top-index parity (2n+1) % 2 = 1 ruling out 2*i = 2n+1.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems including edge_inv_free, edge_inv_order_reversing, and arr_split_diag_strict.
