# Sweep #15767 — Labeled Partial Orders and Topologies on 20 Points (`arXiv:2612.07927`, Cycle #1320)

- **Date:** 2026-12-07
- **Paper:** *The number of labeled partial orders and topologies on 20 points*, `arXiv:2612.07927` (`math.CO/cs.DM`)
- **Contribution:** [#14745 — `contributions/2026-12-07_ayala_posets_topologies_20/NOTE.md`](../contributions/2026-12-07_ayala_posets_topologies_20/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-15797` | **Lemma ID:** `LEM-2026-12-07-333316679`
- **Verification:** **CLEAN PASS** — 41/41 exact poset enumeration, Stirling transform, CRT reconstruction, and prop:minima checks pass (SHA-256 `02bdee9cdb513c3e95b3bbdbd455e787a9d362cc14327bf443df238d51b776a3`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified exact published values P(20), T(20), topoffset, and G(17,3) alongside unique 64-bit 4-prime CRT reconstruction.
- Exhaustively verified labeled posets P(n), topologies T(n), and Erne-Stege inclusion-exclusion eq:minima for G(n,3) on n=1..4.
- Verified Table 1 core total (69,648,249,299,517), shard total (471,634), mr <= 72 bound, and alternating binomial identities.
