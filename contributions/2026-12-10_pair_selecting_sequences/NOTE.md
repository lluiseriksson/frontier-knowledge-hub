# On a special class of Pair-Selecting Sequences (`arXiv:2612.08836`)

- **Cycle:** `#3187` | **Contrib:** `#25442` | **Sweep:** `#28313`
- **Opportunity ID:** `OPP-2026-12-10-28218`
- **Domain:** `Combinatorics / Discrete Mathematics (math.CO; cs.DM)`
- **Python Verifier (`-W error`):** [`verify_pair_selecting_sequences.py`](./verify_pair_selecting_sequences.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=96048ff4c3f250bfdf3b0ef432ab749b9ee1639c801c78b1979821cc785d44d7`
- **Lean 4.36.0 Module:** [`PairSelectingSequences.lean`](./PairSelectingSequences.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies fixed-point-free involution 2-orbit decomposition on Z_k^2 with k^2/2 disjoint orbits and PSSx bound m <= k^2/2 - 1 lemma:PSSx_n2_f0 across even/odd k/2 cases.

- Verified 3 exact combinatorial orbit-counting suites confirming k^2/2 fixed-point-free involution pair orbits and bound m <= 17 at k=6
- Formalized 20 Init-only Lean 4.36.0 theorems including involution_half_pair_orbits, odd_half_k_even, and k_six_bound_seventeen (ALL_ZERO_BAD)
