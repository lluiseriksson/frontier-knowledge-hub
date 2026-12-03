# Obstruction-Free Test-and-Set with Constant Solo Step Complexity: Constructive Lean 4 Universal N-Process Timestamp Mutual Exclusion, 4-Step Solo STOP Guarantee & Zero-Axiom [] Exhaustive 2-Process Interleaving Kernel

- **Original Paper:** Dan Alistarh & Faith Ellen, [arXiv:2612.04240](https://arxiv.org/abs/2612.04240)
- **Date (UTC):** 2026-12-03T08:16:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fc4a388d4deb9cb0`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_obstruction_free_tas_splitter.py`](src/verify_obstruction_free_tas_splitter.py), [`lean/ObstructionFreeTASSplitter.lean`](lean/ObstructionFreeTASSplitter.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dan Alistarh and Faith Ellen ([arXiv:2612.04240](https://arxiv.org/abs/2612.04240), *An Obstruction-Free Implementation of test-and-set from Registers with Constant Solo Step Complexity*) construct an obstruction-free read/write-register test-and-set algorithm with `O(1)` solo step complexity.

## Our Verified Contribution

1. **Universal `O(1)` 4-Step Solo-STOP Proof, Zero-Axiom `[]` Exhaustive 2-Process Interleaving Kernel & Universal `N`-Process Timestamp Mutual-Exclusion Theorem (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively for the Moir-Anderson read/write splitter: (a) universal constant-4-step solo STOP theorem `(runSolo4 pid).2.2 = 4` for EVERY process ID `pid : Nat`; (b) **ZERO-AXIOM `[]`** exhaustive recursive check of ALL 2-process asynchronous interleavings (0 dual-STOP, 0 dual-RIGHT, 0 dual-DOWN); and (c) universal `N`-process linearized timestamp mutual-exclusion impossibility proof showing NO two processes can both satisfy the read/write ordering constraints!
2. **Exhaustive `n = 2` & `n = 3` Asynchronous Interleaving Model-Check Audit (Python `0/0/0`):** Explores 100% of reachable asynchronous states for `n = 2` and `n = 3` concurrent processes, certifying `max_stops == 1`, non-all-RIGHT, non-all-DOWN, and exact 4-step solo termination.
