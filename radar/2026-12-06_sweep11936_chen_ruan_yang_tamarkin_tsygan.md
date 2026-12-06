# Sweep #11936 — Tamarkin-Tsygan Calculus and Witt W(0,0) Subalgebra of Iyudu-Shkarin Koszul Algebra (`arXiv:2509.12984`, Cycle #1049)

- **Date:** 2026-12-06
- **Paper:** *A Computation of the Tamarkin--Tsygan Calculus*, `arXiv:2509.12984` (`Homological Algebra, Noncommutative Geometry & Algebraic Morse Theory`)
- **Contribution:** [#11205 — `contributions/2026-12-06_chen_ruan_yang_tamarkin_tsygan/NOTE.md`](../contributions/2026-12-06_chen_ruan_yang_tamarkin_tsygan/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11966` | **Lemma ID:** `LEM-2026-12-06-333316408`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_chen_ruan_yang_tamarkin_tsygan.py`, `-W error`, 2356 checks: Iyudu-Shkarin Grobner normal form associativity, two-sided Koszul complex d^2 = 0 & W(0,0)^+ Witt-density Jacobi checks) + Lean 4.36.0 (`ChenRuanYangTamarkinTsygan.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `939b47716a24f952ed8e1c4b0a25845c010264d45f8b2a845c3b0d4afa862337`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Algebraic Morse Tamarkin-Tsygan Calculus (Thms. thm:Comparision from K to B): constructs explicit homotopy equivalences between Koszul and bar complexes for non-monomial A, collapsing non-unit cup products.
- Embedded Witt & Tensor-Density Algebra (Cor. cor: sub Witt of HH): proves [L_n, L_m] = (m-n) L_{m+n} and [L_n, I_m] = m I_{m+n} generate a W(0,0)^+ Lie subalgebra inside HH^*(A).
