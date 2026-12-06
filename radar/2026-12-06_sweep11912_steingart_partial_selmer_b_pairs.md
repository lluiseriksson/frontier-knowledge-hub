# Sweep #11912 — Partial Bloch-Kato Selmer Groups of B-Pairs as Cohomological Delta Functors (`arXiv:2510.00775`, Cycle #1025)

- **Date:** 2026-12-06
- **Paper:** *Partial Bloch--Kato Selmer groups of B-pairs as delta functors*, `arXiv:2510.00775` (`p-Adic Hodge Theory, Selmer Groups & Iwasawa Theory`)
- **Contribution:** [#11181 — `contributions/2026-12-06_steingart_partial_selmer_b_pairs/NOTE.md`](../contributions/2026-12-06_steingart_partial_selmer_b_pairs/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11942` | **Lemma ID:** `LEM-2026-12-06-333316384`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_steingart_partial_selmer_b_pairs.py`, `-W error`, 1,395 checks: exact Euler-Poincare characteristic, Tate duality pairings & flag specialization checks) + Lean 4.36.0 (`SteingartPartialSelmerBPairs.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `67e2cadd1e964261c33f6506e96404d6e118f657c3e2fca21e226ffc549d003b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Cohomological Delta Functor Extension: promotes Ding's partial Bloch-Kato Selmer group H^1_{g,J} to H^i_{g,J} satisfying exact Ext interpretation and short exact sequences.
- Euler-Poincare & Tate Duality for Field Coefficients: proves chi_{g,J}(W) = -rank(W)([K:Q_p] - |J|) and canonical local Tate duality under chi_D.
