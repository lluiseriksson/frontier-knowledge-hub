# What Is a Skew Left Brace and Which Set-Theoretic Yang-Baxter Solutions Does It Cover? (`arXiv:2612.11635`)

- **Cycle:** `#1758` | **Contrib:** `#17929` | **Sweep:** `#19320`
- **Opportunity ID:** `OPP-2026-12-08-19350`
- **Domain:** `Quantum Algebra & Group Theory (math.QA, math.GR)`
- **Python Verifier (`-W error`):** [`verify_skew_left_braces_braid_solutions.py`](./verify_skew_left_braces_braid_solutions.py) — `CHECKS=20`, `OVERALL: ALL PASS`, `CERT_SHA256=288b227626b3c669a3268cfb35ef053b831e15cc1ba471e7b5eb1e35c28872a9`
- **Lean 4.36.0 Module:** [`lean/SkewLeftBracesBraidSolutions.lean`](./lean/SkewLeftBracesBraidSolutions.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Characterizes skew-brace set-theoretic Yang-Baxter solutions R_B(x,y) = (l_x(y), r_y(x)) via derived racks, the SLB-to-BR adjunction, and non-involutive group racks.

- Exhaustively verified skew brace axioms, non-degeneracy, Lemma identities (1)-(5), and the full braid equation R12 R23 R12 = R23 R12 R23 over nontrivial Z_4 (64) & Z_6 (216) braces
- Checked non-involutive trivial skew-brace conjugation rack on S_3 across all 216 triples and derived-rack involutivity equivalence
- Formalized 20 Init-only Lean 4.36.0 decidable theorems certifying all 64 braid triples, skew-brace distributivity, inverse laws, and (B1) cocycle condition on Z_4 (ALL_ZERO_BAD)
