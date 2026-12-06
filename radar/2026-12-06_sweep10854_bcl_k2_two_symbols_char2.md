# Sweep #10854 — Chain Lemma, Well-Defined 4-Symbol Invariant {a,b,c,d}_2 & Single-Symbol Lift in K_2(F)/2K_2(F) (char 2) (`arXiv:2604.15928`, Cycle #857)

- **Date:** 2026-12-06
- **Paper:** *Sums of two symbols in K_2(F)/2K_2(F) in characteristic two*, `arXiv:2604.15928` (`Milnor K-Theory in Characteristic 2, Bilinear Pfister Forms & Symbol Length Bounds`)
- **Contribution:** [#10305 — `contributions/2026-12-06_bcl_k2_two_symbols_char2/NOTE.md`](../contributions/2026-12-06_bcl_k2_two_symbols_char2/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10884` | **Lemma ID:** `LEM-2026-12-06-333316216`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_bcl_k2_two_symbols_char2.py`, `-W error`, 661 exact char-2 Steinberg-antisymmetry/GF(2^5)-Frobenius/Pfister checks, sha256 `8a6cadab3784a61c052f65c80d54b91253b4aff631eca15076dbe85ef80fbe30`) + Lean 4.36.0 (`BclK2TwoSymbolsChar2.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `8a6cadab3784a61c052f65c80d54b91253b4aff631eca15076dbe85ef80fbe30`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Characteristic-2 chain lemma (Section 3): connects equivalent decompositions of A = {a,b}_2 + {c,d}_2 by elementary symbol-graph moves.
- K_4/2 single-symbol lifting criterion: {a,b,c,d}_2 = 0 in K_4(F)/2K_4(F) iff A is congruent to one symbol in K_2(F)/4K_2(F).
- Mod-2^m symbol length bounds: upper-bounds symbol length in K_2(F)/2^m K_2(F) for sums of <= 4 symbols in K_2(F)/2^{m+1}K_2(F).
