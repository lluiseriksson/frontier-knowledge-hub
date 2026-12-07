# Sweep #17668 — Monotone MUS Enumeration in Compressed BWT Space (`arXiv:2612.07135`, Cycle #1441)

- **Date:** 2026-12-07
- **Paper:** *Monotone Enumeration of Minimal Unique Substrings in Compressed Space*, `arXiv:2612.07135` (`cs.DS`)
- **Contribution:** [#16521 — `contributions/2026-12-07_monotone_mus_enumeration_bwt/NOTE.md`](../contributions/2026-12-07_monotone_mus_enumeration_bwt/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17698` | **Lemma ID:** `LEM-2026-12-07-333316800`
- **Verification:** **CLEAN PASS** — 20/20 Lean 4.36.0 zero-axiom theorems + exact string MUS/PLCP staircase & BWT-run verifier (SHA-256 `cf32e4dcb613d6752b0afbcf62f70e4b7473d24013c3abdbd21e49fd302e6a28`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Reduced left-to-right minimal unique substring (MUS) enumeration to checking strict increases R(i) < R(i+1) of the shortest unique prefix endpoint R(i) = i + D_T(i).
Merged O(r) predecessor/successor sampled PLCP lists A, B into refined intervals where R(i) stays constant at max(j_A+A(j_A), j_B+B(j_B)).
Achieved O(r) time, O(1)-extra-word MUS enumeration from sampled PLCPs and O(r log^4 n)-time, O(r)-space construction from the bare RLBWT.
