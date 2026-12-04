# Sweep #4719 — STILL: Dependent Session Type Tactics via Delayed Partitioning (`arXiv:2612.04693`, Cycle #345)

- **Date:** 2026-12-04
- **Paper:** *A Tactic-Based Prover for Dependent Session Types: Exploiting Curry-Howard to Develop Correct-by-Construction Concurrent Processes*, `arXiv:2612.04693` (`cs.LO` / `cs.PL`)
- **Contribution:** [#4617 — `contributions/2026-12-04_still_linear_tactics/NOTE.md`](../contributions/2026-12-04_still_linear_tactics/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4744` | **Lemma ID:** `LEM-2026-12-04-333315705`
- **Verification:** **CLEAN PASS** — pure-stdlib ILL kernel, hiding & 24-interleaving verifier `OVERALL: ALL PASS` (SHA-256 `462a6ff23b6cc14f5699721ff0b2b5323cd668814a15df48d5ba0ef63f235fba`) + 20-theorem deep-embedded zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
1. **Delayed-Partition Hiding & Constructive Kernel Bridge (`thm:mech_sound`, `lem:mech_disjoint`):** Independently implemented the ILL sequent kernel (`Id`, `1R`, `1L`, `TensorR`, `TensorL`, `ImpliesR`, `ImpliesL`, `WithR`), recursive `hide(c)` traversal, and subgoal-tree soundness across `B * A`, `(A * A) -o (A * A)`, `(A * B) & (A * B)`, and all `24` closing permutations of 4-way tensors.
2. **Deep-Embedded Lean 4 Mechanization (`T1`–`T20`):** Deep-embedded `ILLTy`, `SubTree`, `hideCtx`, `WfTree`, and `ILLDerivable` in zero-dependency Lean 4, proving constructively (`0 Classical.choice`) multiplicative disjointness (`T8`–`T9`), kernel `p -o 1` rejection (`T10`, `T17`), additive reuse (`T14`), and order-independent resource-hiding composition (`T20`).
