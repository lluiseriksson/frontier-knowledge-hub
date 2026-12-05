# Sweep #8348 — Lean RH/GRH AArch64 Independent Checking (`arXiv:2611.39024`, Cycle #567)

- **Date:** 2026-12-05
- **Paper:** *From Proof Construction to Independent Checking: Reproducing the Lean Verification of RH and Dirichlet GRH on AArch64*, `arXiv:2611.39024` (`Formal Verification / Proof Checking / Automated Reasoning (Lean 4 AArch64)`)
- **Contribution:** [#8064 — `contributions/2026-12-05_lean_rh_aarch64_checking/NOTE.md`](../contributions/2026-12-05_lean_rh_aarch64_checking/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-8378` | **Lemma ID:** `LEM-2026-12-05-333315927`
- **Verification:** **CLEAN PASS** — verify_lean_rh_aarch64_checking.py + LeanRhAarch64Checking.lean (20 theorems, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `4d8479457a399181d4acf3f5a5bbe9f23a222de82a75404fdd47d9d1cdd96dd4`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Reconciled Alpoge vs. compact lsernau/grh-lean (72fead10): 17,374,215 -> 112,827 physical lines (76,149 code lines, >67% code density) across 794 modules and 9,841 solution Lake jobs (8,625 Mathlib + 1,216 project/deps).
Verified Comparator 5-target challenge/solution DAG propagation and strict axiom whitelist {propext, Quot.sound, Classical.choice} rejecting sorryAx and custom axioms.
Reconciled 7 sequential checker verdicts on DGX Spark AArch64 (cpus 0-7, 2/5 of 20 cores) including +3 exported declaration delta (204,580 in lean4lean vs. 204,583 in con-leche/con-ron) across 188 checks and 20 constructive Lean 4.36.0 theorems.
