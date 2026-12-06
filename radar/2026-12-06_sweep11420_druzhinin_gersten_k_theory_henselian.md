# Sweep #11420 — Gersten Conjecture for K-Theory on Essentially Smooth Local Henselian DVR-Schemes (`arXiv:2512.01923`, Cycle #978)

- **Date:** 2026-12-06
- **Paper:** *Gersten conjecture for K-theory on henselian schemes and phi-motivic localisation*, `arXiv:2512.01923` (`Motivic Homotopy Theory, Algebraic K-Theory & Arithmetic Geometry`)
- **Contribution:** [#10758 — `contributions/2026-12-06_druzhinin_gersten_k_theory_henselian/NOTE.md`](../contributions/2026-12-06_druzhinin_gersten_k_theory_henselian/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11450` | **Lemma ID:** `LEM-2026-12-06-333316337`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_druzhinin_gersten_k_theory_henselian.py`, `-W error`, 664 checks) + Lean 4.36.0 (`DruzhininGerstenKTheoryHenselian.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `9e4505f1ad24373da3e6ddeeb7d258141ef12af952c6b880fd6b16d0579a0f1b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Phi-Motivic Localization (Sections 1-6): constructs L_{phi, A^1, beta} yielding unconditional support-extension triviality and Cousin complex acyclicity.
- Gersten Conjecture over DVR Bases (Theorem 8.x): combines Cousin triviality with KGL cellularity to prove Gersten injectivity and exactness on essentially smooth local Henselian B-schemes.
