# Sweep #11451 — Rationality of Cycles Modulo 2 on Characteristic-2 Quadrics (`arXiv:2510.22502`, Cycle #1009)

- **Date:** 2026-12-06
- **Paper:** *Rationality of cycles modulo 2 on products of generically smooth quadrics in characteristic 2*, `arXiv:2510.22502` (`Quadratic Forms, Chow Motives & Algebraic Geometry in Characteristic 2`)
- **Contribution:** [#10789 — `contributions/2026-12-06_scully_zhu_char2_quadrics_mdt/NOTE.md`](../contributions/2026-12-06_scully_zhu_char2_quadrics_mdt/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11481` | **Lemma ID:** `LEM-2026-12-06-333316368`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_scully_zhu_char2_quadrics_mdt.py`, `-W error`, 140 checks: exact F_4/F_2 Witt equivalence, nonsingular completions & type (r, s) bounds) + Lean 4.36.0 (`ScullyZhuChar2QuadricsMdt.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `94ef8d8962ca630a17ce92575cd64494a42edf002cffcb99d95f1aba07c43a05`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Characteristic-2 MDT & Stable-Birational Grassmannians: extends Vishik's Grassmannian decomposition and Karpenko's correspondence algebra to products of generically smooth char-2 quadrics.
- Hoffmann-Laghribi Degenerate Pfister Neighbours: reduces the degenerate Pfister neighbour problem to Vishik binary summands and resolves excellent connections in dim <= 9.
