# An Implicit Reversible Characterization of Two-Way Bijections (`arXiv:2612.09705`)

- **Cycle:** `#2848` | **Contrib:** `#23238` | **Sweep:** `#25749`
- **Opportunity ID:** `OPP-2026-12-10-25654`
- **Domain:** `Reversible Computing & Complexity Theory, ForNo Stack Automata (cs.CC, cs.LO, cs.PL)`
- **Python Verifier (`-W error`):** [`verify_forno_bijections.py`](./verify_forno_bijections.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6359d21104be51417baff4bbe41462918323de9764546f37a159047dd80aae06`
- **Lean 4.36.0 Module:** [`ForNoReversibleBijections.lean`](./ForNoReversibleBijections.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Exhaustively verifies & completely mechanizes ForNo stack-counter two-sided bijection spop_n(spush_n(s,c)) = (s,c) = spush_n(spop_n(s,c)) and full zero-garbage program inversion P; -P = Id.

- Verified 3 exhaustive finite-state & syntactic reversal suites over all stacks length <= 4 on {0,1,2} and counters c=0..4
- Mechanized 20 Init-only inductive Lean 4.36.0 theorems including spop_spush_inverse, spush_spop_inverse, and eval_op_seq_invert_left (ALL_ZERO_BAD)
