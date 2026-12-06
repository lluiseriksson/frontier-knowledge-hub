# Sweep #10938 — Transition Equations for Classical Double Grothendieck Polynomials & K-Schur P/Q Positivity (`arXiv:2512.19045`, Cycle #941)

- **Date:** 2026-12-06
- **Paper:** *Classical double Grothendieck transitions*, `arXiv:2512.19045` (`Equivariant K-Theory, Schubert Calculus & Bialgebras`)
- **Contribution:** [#10389 — `contributions/2026-12-06_marberg_classical_double_grothendieck_transitions/NOTE.md`](../contributions/2026-12-06_marberg_classical_double_grothendieck_transitions/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10968` | **Lemma ID:** `LEM-2026-12-06-333316300`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_marberg_classical_double_grothendieck_transitions.py`, `-W error`, 127 exact Weyl B/C/D signed-permutation, Grassmannian strict-partition, and K-supersymmetry checks, sha256 `ab0b1f57d1547da68de0a906724e5c296aef640b4e16b4d6ce251256e3ced07c`) + Lean 4.36.0 (`MarbergClassicalDoubleGrothendieckTransitions.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `ab0b1f57d1547da68de0a906724e5c296aef640b4e16b4d6ce251256e3ced07c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Classical Double Grothendieck Transitions (Theorem bcd-thm2): lifts Lascoux-Weigandt type-A K-transitions to types B, C, and D.
- Positive K-Schur P/Q Bialgebras (Theorems conj1, k-stanley-positivity-thm, fc-prop): settles positivity conjectures for K-Stanley and skew GP/GQ expansions and coproducts.
