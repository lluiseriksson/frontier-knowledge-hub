# Sweep #18771 — Exact 15-Gate Cubic Threshold, PG(3,2) Line Weights & Steane Magic T-State Optima (`arXiv:2612.10263`, Cycle #1654)

- **Date:** 2026-12-08
- **Paper:** *Tight Bounds for Magic T-State Preparation*, `arXiv:2612.10263` (`Quantum Error Correction, Fault-Tolerant Magic State Distillation & Reed-Muller Codes (quant-ph)`)
- **Contribution:** [#17504 — `contributions/2026-12-08_magic_t_state_tight_bounds/NOTE.md`](../contributions/2026-12-08_magic_t_state_tight_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18801` | **Lemma ID:** `LEM-2026-12-08-333317013`
- **Verification:** **CLEAN PASS** — python -W error verify_magic_t_state_tight_bounds.py -> CHECKS=431/431, OVERALL: ALL PASS; lean -DwarningAsError=true MagicTStateTightBounds.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `cc18238c365e868a5ef61f6a30bbf479fadd61d47b486d9d758f1fdeae002a97`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exhaustive PG(3, 2) 15-point / 35-line incidence geometry check partitioning 7 inside and 28 single-hit outside lines relative to the 7-qubit Steane Fano output subspace
Exact Q verification of cubic optimality plateau B*(0) = 21859/6750 (17 qubits), B*(1) = 5194/1125 = (854*7 + 343*28)/3375 (28 qubits = 7 disjoint quartets), N>=48 output floors 23/2250 & 812/675, and crossover root in (7/10, 3/4)
Constructive Lean 4.36.0 proofs of scaled timed-loss monotonicity 343*m + 3577 <= scaledTimedLoss m h, Kasami weight-24 derivative lower bound |S cap (S+lambda)| >= 8, and higher-order hull bounds
