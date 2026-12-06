# Sweep #11421 — Assembler-to-Squares K-Theory Equivalence and Spectral Lift of Definable Euler Characteristic (`arXiv:2512.01813`, Cycle #979)

- **Date:** 2026-12-06
- **Paper:** *All K-theory is squares K-theory*, `arXiv:2512.01813` (`Scissors Congruence, Assemblers & Squares K-Theory`)
- **Contribution:** [#10759 — `contributions/2026-12-06_kuijper_all_k_theory_squares/NOTE.md`](../contributions/2026-12-06_kuijper_all_k_theory_squares/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11451` | **Lemma ID:** `LEM-2026-12-06-333316338`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_kuijper_all_k_theory_squares.py`, `-W error`, 515 checks) + Lean 4.36.0 (`KuijperAllKTheorySquares.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `58d165ec76fa089350f2181e138ab001911995af75df962c193f51b102e7ca77`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Assembler vs Squares Equivalence (Theorem A & Props B-D): constructs squares categories with complements so K(A) ~ K^square(C^{min}) and proves |T_bullet C| ~ |S^square_bullet C|.
- Spectral Lift of O-Minimal Euler Characteristic (Section 1.3): lifts chi: K_0(Def(R)) -> Z directly to a map of K-theory spectra using the squares model.
