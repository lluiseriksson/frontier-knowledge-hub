# Sweep #778 — Obstruction-Free Test-and-Set with Constant Solo Step Complexity: Constructive Lean 4 Universal N-Process Timestamp Mutual Exclusion, 4-Step Solo STOP Guarantee & Zero-Axiom [] Exhaustive 2-Process Interleaving Kernel (`arXiv:2612.04240`)

- **Date (UTC):** 2026-12-03T08:16:18Z
- **Original author(s):** Dan Alistarh & Faith Ellen ([arXiv:2612.04240](https://arxiv.org/abs/2612.04240))
- **Contribution:** `contributions/2026-12-03_obstruction-free-tas-splitter-4step-solo-and-mutex-lean` (#750)
- **Verification:** Python `0/0/0` (`fc4a388d4deb9cb0`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal 4-Step Solo-STOP, Zero-Axiom `[]` 2-Process Interleaving Kernel & Universal `N`-Process Timestamp Mutex Proof (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** machine-checks mutual exclusion and `O(1)` solo steps.
  - **Exhaustive `n = 2, 3` Asynchronous State-Space Model-Check Audit (`0/0/0`):** verifies 100% of terminal interleavings satisfy all 4 splitter invariants.
