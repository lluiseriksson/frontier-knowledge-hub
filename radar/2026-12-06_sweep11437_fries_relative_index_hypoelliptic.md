# Sweep #11437 — The Relative Index Theorem for Hypoelliptic Differential Operators and Invertibility at Infinity (`arXiv:2511.06375`, Cycle #995)

- **Date:** 2026-12-06
- **Paper:** *The relative index theorem and a characterization of Fredholm operators*, `arXiv:2511.06375` (`Index Theory, Hypoelliptic Operators & Unbounded KK-Theory`)
- **Contribution:** [#10775 — `contributions/2026-12-06_fries_relative_index_hypoelliptic/NOTE.md`](../contributions/2026-12-06_fries_relative_index_hypoelliptic/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11467` | **Lemma ID:** `LEM-2026-12-06-333316354`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_fries_relative_index_hypoelliptic.py`, `-W error`, 126 checks) + Lean 4.36.0 (`FriesRelativeIndexHypoelliptic.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `28bb28ca2512839958a02178612b86d1752e4adfb8623611853d148679120c9f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- KK-Free Hypoelliptic Relative Index Theorem (Sections 1-4): proves index differences of locally modified Heisenberg-calculus operators are computable locally without KK-theory.
- Invertibility at Infinity <=> Fredholmness: shows Gromov-Lawson/Bunke invertibility at infinity is both necessary and sufficient, generalizing Persson's essential spectrum lemma and linking to Wahl's truly unbounded Kasparov modules.
