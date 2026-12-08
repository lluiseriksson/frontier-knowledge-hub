# Sweep #18175 — Quantum Shot Progressive Fidelity (`arXiv:2612.08644`, Cycle #1503)

- **Date:** 2026-12-08
- **Paper:** *Optimizing Quantum Measurement Shots*, `arXiv:2612.08644` (`Quantum Computing / Measurement Optimization (quant-ph)`)
- **Contribution:** [#17003 — `contributions/2026-12-08_quantum_shot_progressive_fidelity/NOTE.md`](../contributions/2026-12-08_quantum_shot_progressive_fidelity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18205` | **Lemma ID:** `LEM-2026-12-08-333316862`
- **Verification:** **CLEAN PASS** — python -W error verify_quantum_shot_progressive_fidelity.py -> CHECKS=111/111, OVERALL: ALL PASS; lean -DwarningAsError=true QuantumShotProgressiveFidelity.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `223b0a9787386b7a9068243e0187d479b150d20492c34f7ba9e440ee4511d1a1`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Pythagorean rational-square verification of Hellinger fidelity F_H(p,q) in [0,1] and two-sided TVD inequalities 1 - sqrt(F_H) <= TVD <= sqrt(1 - F_H)
Progressive Fidelity PF(s_k) expectation averaging over R noisy hardware repetitions in [0,1]
Monotonicity of optimal shot recommendation s*(alpha) under quality tolerance alpha in (0,1)
