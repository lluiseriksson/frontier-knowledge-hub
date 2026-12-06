# Sweep #10918 — Hazewinkel-Koszul Poincare Duality for Graded/DG Lie Algebras & Open Calabi-Yau Structures (`arXiv:2601.16375`, Cycle #921)

- **Date:** 2026-12-06
- **Paper:** *Duality for graded Lie algebras*, `arXiv:2601.16375` (`DG Lie Algebras, Koszul Duality & Open Calabi-Yau Categories`)
- **Contribution:** [#10369 — `contributions/2026-12-06_lazarev_tang_graded_lie_duality/NOTE.md`](../contributions/2026-12-06_lazarev_tang_graded_lie_duality/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10948` | **Lemma ID:** `LEM-2026-12-06-333316280`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_lazarev_tang_graded_lie_duality.py`, `-W error`, 23 exact dg-complex contractible degree |V| and supermatrix supertrace bracket checks, sha256 `a03f9236c434d5456da0d98b745c2d422b2a81ba539802d6fa1493f0d1d95d91`) + Lean 4.36.0 (`LazarevTangGradedLieDuality.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `a03f9236c434d5456da0d98b745c2d422b2a81ba539802d6fa1493f0d1d95d91`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Open Serre duality & CY dg Hopf categories (Theorem thm:Serre, Cor. cor:HopfCY): establishes open Serre duality for (Perf(A), pvd(A)) upgrading to open n-CY when A is n-Gorenstein.
- Dualizing complex & adjoint supertrace (Theorems the:1-dim, thm:super-g-trace, derived-CE-comod): extends Hazewinkel-Koszul duality to graded/dg Lie algebras and elliptic spaces.
