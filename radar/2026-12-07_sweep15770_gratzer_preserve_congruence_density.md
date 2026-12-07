# Sweep #15770 — Congruence Density Preservation & 2^r Sublattices (`arXiv:2612.07935`, Cycle #1323)

- **Date:** 2026-12-07
- **Paper:** *Which finite lattice extensions preserve congruence density?*, `arXiv:2612.07935` (`math.CO`)
- **Contribution:** [#14748 — `contributions/2026-12-07_gratzer_preserve_congruence_density/NOTE.md`](../contributions/2026-12-07_gratzer_preserve_congruence_density/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-15800` | **Lemma ID:** `LEM-2026-12-07-333316682`
- **Verification:** **CLEAN PASS** — 8/8 exhaustive sublattice lattice-closure, iff comparability, and 2^r doubling checks pass (SHA-256 `7b92f9c09201df0fb3d7608d41b386c2048677e7042c18303bfe607d5b23163c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Exhaustively checked all sublattices of B_2 + B_2, C_1 + B_2 + C_1, N_5, M_3, and B_2 + C_2 confirming cd(L)=cd(S) iff L-S is comparable to all of L.
- Verified cor:intermediate: whenever cd(L)=cd(S) and r=|L|-|S|, all 2^r sets S U U are sublattices with |Con(S U U)| = 2^{|U|} |Con S|.
- Verified Figure 1 dichotomy (B_2 + top preserves cd=1/2 with 8 congruences vs N_5 drops to 5/16).
