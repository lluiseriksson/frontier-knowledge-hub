# Sweep #6525 — Bounded Arithmetic and Alphabetic Turing Machines over Structures (`arXiv:2611.39493`, Cycle #493)

- **Date:** 2026-12-05
- **Paper:** *Computational Complexity and Bounded Arithmetic over First-Order Structures*, `arXiv:2611.39493` (`math.LO / cs.CC`)
- **Contribution:** [#6312 — `contributions/2026-12-05_bounded_arithmetic_structures/NOTE.md`](../contributions/2026-12-05_bounded_arithmetic_structures/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6550` | **Lemma ID:** `LEM-2026-12-05-333315853`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `55063d5ab0026267bde47d97732da3925f5372b30ae21f34e9a8006172857cfe`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified 2,945 string/repetition/length axioms, 672 subword multiplicity checks <= n(n+1)/2+1, and 24 block-projection (X)^L_I identities without a number sort.
Verified BOOL and exact-Fraction RCOF axioms, an oblivious Q-alphabetic Cook-Levin formula Phi_x, and 2,048 Buss NIA cut witnessing checks confirming invariants Delta, Xi_0, Xi_1.
Proved 20 constructive zero-axiom Lean 4.36.0 theorems covering string axioms, repetition length comparison, triangular subword counts, trace block bounds, and NIA witnessing discharge, reaching 8,820 total theorems.
