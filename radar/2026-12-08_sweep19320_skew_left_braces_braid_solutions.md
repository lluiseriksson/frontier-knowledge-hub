# Sweep #19320 — What Is a Skew Left Brace and Which Set-Theoretic Yang-Baxter Solutions Does It Cover? (`arXiv:2612.11635`, Cycle #1758)

- **Date:** 2026-12-08
- **Paper:** *What Is a Skew Left Brace and Which Set-Theoretic Yang-Baxter Solutions Does It Cover?*, `arXiv:2612.11635` (`Quantum Algebra & Group Theory (math.QA, math.GR)`)
- **Contribution:** [#17929 — `contributions/2026-12-08_skew_left_braces_braid_solutions/NOTE.md`](../contributions/2026-12-08_skew_left_braces_braid_solutions/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19350` | **Verifier SHA-256:** `288b227626b3c669a3268cfb35ef053b831e15cc1ba471e7b5eb1e35c28872a9`
- **Verification:** **CLEAN PASS** — `python -W error verify_skew_left_braces_braid_solutions.py` -> `CHECKS=20`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SkewLeftBracesBraidSolutions.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Exhaustively verified skew brace axioms, non-degeneracy, Lemma identities (1)-(5), and the full braid equation R12 R23 R12 = R23 R12 R23 over nontrivial Z_4 (64) & Z_6 (216) braces
- Checked non-involutive trivial skew-brace conjugation rack on S_3 across all 216 triples and derived-rack involutivity equivalence
- Formalized 20 Init-only Lean 4.36.0 decidable theorems certifying all 64 braid triples, skew-brace distributivity, inverse laws, and (B1) cocycle condition on Z_4 (ALL_ZERO_BAD)
