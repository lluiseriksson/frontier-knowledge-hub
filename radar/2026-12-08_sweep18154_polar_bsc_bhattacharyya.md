# Sweep #18154 — Channel-Transition Descent, Binomial Parity Splits & O(N) BSC Polar Bhattacharyya Formulas (`arXiv:2612.07288`, Cycle #1482)

- **Date:** 2026-12-08
- **Paper:** *Recurrent and Exact Formulas for Bhattacharyya Parameters of Coordinate Channels of a Polar Code Constructed over a Memoryless BSC*, `arXiv:2612.07288` (`math.CO / cs.IT`)
- **Contribution:** [#16982 — `contributions/2026-12-08_polar_bsc_bhattacharyya/NOTE.md`](../contributions/2026-12-08_polar_bsc_bhattacharyya/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18184` | **Lemma ID:** `LEM-2026-12-08-333316841`
- **Verification:** **CLEAN PASS** — exact Q Arikan weight descent, Lemma 1 bijection counts & Theorem 3 formulas verifier (SHA-256 `d7abc32e39863460731e2c29b5acf7ebff8ad2a9f9b2b27ec99aa020924ec501`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Channel parameter q_s(p) = (1-(1-2p)^(2^s))/2 satisfies 1-2q_s = (1-2p)^(2^s), descending coordinate polynomial F_{n,i,z} and even weight convolutions.
- Block-symmetry involution N_0 <-> N_1 proves Lemma 1 exact signed binomial cardinalities |V_j| across balanced even-weight blocks.
- Binomial parity splitting collapses A(0), A(1) into closed-form O(N)-addition Bhattacharyya formulas at coordinate channels i = 2^m +- 1.
