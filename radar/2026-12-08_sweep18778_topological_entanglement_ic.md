# Sweep #18778 — Irreducible Correlation Filtration & Exact Symplectic Structure of Topological Entanglement Entropy (`arXiv:2612.10265`, Cycle #1661)

- **Date:** 2026-12-08
- **Paper:** *Unraveling the structure of topological entanglement entropy through irreducible correlations*, `arXiv:2612.10265` (`Quantum Information, Stabilizer Codes & Topological Phases (quant-ph, cond-mat.str-el)`)
- **Contribution:** [#17511 — `contributions/2026-12-08_topological_entanglement_ic/NOTE.md`](../contributions/2026-12-08_topological_entanglement_ic/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18808` | **Lemma ID:** `LEM-2026-12-08-333317020`
- **Verification:** **CLEAN PASS** — python -W error verify_topological_entanglement_ic.py -> CHECKS=2712/2712, OVERALL: ALL PASS; lean -DwarningAsError=true TopologicalEntanglementIc.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `1a12107ff9bef00219c60238597369fdeee1b2c62badb75164298423bcff0f5a`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact GF(2) symplectic tableau for the 6x6 Kitaev Toric Code (72 qubits, rank 72) verifying Theorem theorem1 annulus quotient dim(S_ABC) - dim(S_AB + S_BC) = 2 (S_LW = 1 bit)
Exact k-IC telescoping verification on the 3x5 Toric Code (C^{(3)}+C^{(4)}+C^{(5)} = 30) matching Theorem theorem2 generator-weight filtration
Exact 6-qubit periodic cluster-state verification of spurious TEE quotient rank 2 alongside 20 Init-only Lean 4.36.0 theorems on stabilizer CMI and Laurent bitcounts
