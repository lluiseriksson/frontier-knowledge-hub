# Sweep #6488 — Proof Dissimilarity Metrics In Kernel And Lean/Mathlib Dependency Closures (`arXiv:2611.31811`, Cycle #456)

- **Date:** 2026-12-05
- **Paper:** *How Far Apart Are Two Proofs? Measuring Proof Dissimilarity in a Proof Kernel and in Lean/Mathlib*, `arXiv:2611.31811` (`cs.LO / math.LO`)
- **Contribution:** [#6275 — `contributions/2026-12-05_proof_dissimilarity/NOTE.md`](../contributions/2026-12-05_proof_dissimilarity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6513` | **Lemma ID:** `LEM-2026-12-05-333315816`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `7870a3b69fed85beda56ae8f01fc6c8900ce71d4e6a43067a7a2425114f1aca3`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Checked all 2,375 ordered triple inequalities across 19 metrics x 125 triples on {E, E', E+, G, F}, certifying 19/19 metric triangle consistency and 7 exact ultrametrics (including Identification-level).
Exhaustively evaluated all 1,024 subsets of the first 10 primes in pure integer arithmetic: Euclid = Furstenberg-1 on 1024/1024, Furstenberg-2 on 0/1024 (universally proved via Nat coprimality in Lean), and Goldbach on 164/1024 = 41/256 (0.160).
Verified all 19 toy and 18 Lean P1..P10 property rows, Lean closure invariants (5435, 5030, 3803 vs citation blowups 16247, 11930, 15681), and 20 zero-axiom Lean 4.36.0 theorems.
