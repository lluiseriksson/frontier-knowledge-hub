# Sweep #14828 — Hamiltonian Path Contractad (`arXiv:2406.06931`, Cycle #1271)

- **Date:** 2026-12-07
- **Paper:** *Operadic structure on Hamiltonian paths and cycles*, `arXiv:2406.06931` (`math.CO`)
- **Contribution:** [#13865 — `contributions/2026-12-07_lyskov_operadic_hamiltonian_contractad/NOTE.md`](../contributions/2026-12-07_lyskov_operadic_hamiltonian_contractad/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-14858` | **Lemma ID:** `LEM-2026-12-07-333316630`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`88/88` bitmask DP, complement reciprocity, Young series & Schroder checks, SHA-256 `ba94698c...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `ba94698c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact HP and HC complement reciprocity across all 43 connected graphs on n=2..4 vertices plus K_5, C_5, W_5, K_{3,3}, prism, and chorded C_6.
Checked exact [m_lambda] coefficients in 1/(1 - sum (-1)^{n-1} p_n) and -log(...) match bitmask-DP HP(K_lambda) and HC(K_lambda) for all partitions of weight <= 6.
Formalized 20 zero-axiom Lean 4.36.0 theorems for contractad length additivity, sequential associativity, altSign parity, K_2..K_4 reciprocity, and Schroder counts.
