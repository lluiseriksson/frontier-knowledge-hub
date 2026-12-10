# Sweep #25749 — An Implicit Reversible Characterization of Two-Way Bijections (`arXiv:2612.09705`, Cycle #2848)

- **Date:** 2026-12-10
- **Paper:** *An Implicit Reversible Characterization of Two-Way Bijections*, `arXiv:2612.09705` (`Reversible Computing & Complexity Theory, ForNo Stack Automata (cs.CC, cs.LO, cs.PL)`)
- **Contribution:** [#23238 — `contributions/2026-12-10_forno_reversible_two_way_bijections/NOTE.md`](../contributions/2026-12-10_forno_reversible_two_way_bijections/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25654` | **Verifier SHA-256:** `6359d21104be51417baff4bbe41462918323de9764546f37a159047dd80aae06`
- **Verification:** **CLEAN PASS** — `python -W error verify_forno_bijections.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ForNoReversibleBijections.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exhaustive finite-state & syntactic reversal suites over all stacks length <= 4 on {0,1,2} and counters c=0..4
- Mechanized 20 Init-only inductive Lean 4.36.0 theorems including spop_spush_inverse, spush_spop_inverse, and eval_op_seq_invert_left (ALL_ZERO_BAD)
