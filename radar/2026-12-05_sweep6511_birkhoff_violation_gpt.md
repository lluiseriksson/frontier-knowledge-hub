# Sweep #6511 — Birkhoff Violation in Even-Polygon GPTs (`arXiv:2406.08803`, Cycle #479)

- **Date:** 2026-12-05
- **Paper:** *Birkhoff Violation in Even-Polygon General Probabilistic Theories: Implications for State Transformations and Information Processing*, `arXiv:2406.08803` (`quant-ph / math-ph`)
- **Contribution:** [#6298 — `contributions/2026-12-05_birkhoff_violation_gpt/NOTE.md`](../contributions/2026-12-05_birkhoff_violation_gpt/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6536` | **Lemma ID:** `LEM-2026-12-05-333315839`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `992527c8f45f35e9b012814aa42af86e551412e889b617332c58d553c46659ca`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Solved all C(8,3)=56 3-facet intersections over exact Q to verify the 36 extreme square-bit channels (16 bistochastic, 8 D4 reversible) and proved RaRe vs BiSto separation via |r1+s1|<=1 vs 2.
Verified 2->1 RAC exact advantage | |2p-1| - |2q-1| |/4 (max 1/4 at edge midpoints) plus finite-copy T^{\otimes n} (n=1..12) and S_{2k} (k=2..20) odd-residue bounds.
Caught Theorem 4 proof typo at Manuscript.tex:768 (e_0^0+e_0^1=u identically gives constant 1/2 rather than (p'+q')/2 from e_1+e_2) and proved 20 zero-axiom Lean 4.36.0 theorems.
