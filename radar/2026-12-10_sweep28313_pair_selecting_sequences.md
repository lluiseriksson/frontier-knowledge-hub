# Sweep #28313 — On a special class of Pair-Selecting Sequences (`arXiv:2612.08836`, Cycle #3187)

- **Date:** 2026-12-10
- **Paper:** *On a special class of Pair-Selecting Sequences*, `arXiv:2612.08836` (`Combinatorics / Discrete Mathematics (math.CO; cs.DM)`)
- **Contribution:** [#25442 — `contributions/2026-12-10_pair_selecting_sequences/NOTE.md`](../contributions/2026-12-10_pair_selecting_sequences/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28218` | **Verifier SHA-256:** `96048ff4c3f250bfdf3b0ef432ab749b9ee1639c801c78b1979821cc785d44d7`
- **Verification:** **CLEAN PASS** — `python -W error verify_pair_selecting_sequences.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PairSelectingSequences.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact combinatorial orbit-counting suites confirming k^2/2 fixed-point-free involution pair orbits and bound m <= 17 at k=6
- Formalized 20 Init-only Lean 4.36.0 theorems including involution_half_pair_orbits, odd_half_k_even, and k_six_bound_seventeen (ALL_ZERO_BAD)
