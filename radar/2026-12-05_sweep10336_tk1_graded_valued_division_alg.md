# Sweep #10336 — Torsion Whitehead Group TK_1 of Tame Valued & Graded Division Algebras (`arXiv:2607.17231`, Cycle #784)

- **Date:** 2026-12-05
- **Paper:** *The group TK_1 of graded and valued division algebras*, `arXiv:2607.17231` (`Division Algebras, Algebraic K-Theory & Valued/Graded Whitehead Groups`)
- **Contribution:** [#9874 — `contributions/2026-12-05_tk1_graded_valued_division_alg/NOTE.md`](../contributions/2026-12-05_tk1_graded_valued_division_alg/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10366` | **Lemma ID:** `LEM-2026-12-05-333316143`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_tk1_graded_valued_division_alg.py`, `-W error`, 733 exact Henselian-mu_K[p]/residue-char/symbol-commutator checks, sha256 `eb36f5366525946e3447dc7a6a3be435913fe1ed75216cb045ac7433f9714e8d`) + Lean 4.36.0 (`Tk1GradedValuedDivisionAlg.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `eb36f5366525946e3447dc7a6a3be435913fe1ed75216cb045ac7433f9714e8d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Exact congruence obstruction: pins down the exact failure of congruence for TK_1(D) as mu_K[p] (and trivial in equichar 0).
- Explicit graded formulas: describes TK_1(E) in terms of E_0, grade group Gamma_E, and conjugation across unramified/totally ramified/semiramified cases.
- Stability & primary decomposition: proves TK_1(E) ~= TK_1(q(E)) and gives graded SK_1 stability and Motiee-type scalar-extension consequences.
