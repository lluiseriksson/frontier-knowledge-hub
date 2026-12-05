# Sweep #6522 — NEXPTIME-Completeness of Boolean Set Theory with Products (`arXiv:2611.38720`, Cycle #490)

- **Date:** 2026-12-05
- **Paper:** *Cartesian Products in Boolean Set Theory: NEXPTIME-Completeness of Satisfiability*, `arXiv:2611.38720` (`cs.LO / math.LO`)
- **Contribution:** [#6309 — `contributions/2026-12-05_bst_cartesian_nexptime/NOTE.md`](../contributions/2026-12-05_bst_cartesian_nexptime/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6547` | **Lemma ID:** `LEM-2026-12-05-333315850`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `a705adb3d1d30aba765b453ac83344923c0889c3e1bb2079c0aa8fb8493d3088`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified literal HF binary-branching grid models (2x2 & 4x4) across 20 branching, 2,880 Q_J bit-equality, and 1,056 carry-pivot successor checks.
Implemented deterministic T*, accessibility, and greedy weak-order recognizer distinguishing HF-SAT, ordinary-only SAT (ex:ordinaryonly), UNSAT (ex:noaccess), and forced k=2..5 target multiplicity.
Proved 20 constructive zero-axiom Lean 4.36.0 theorems (including Kuratowski injectivity, Boolean branching homomorphisms, carry arithmetic, & weak-order soundness), reaching 8,760 total theorems.
